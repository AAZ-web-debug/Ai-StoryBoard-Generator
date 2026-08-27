import os
import httpx
from pathlib import Path
from typing import Optional
from openai import OpenAI
from app.config import settings
from app.models import Story, Scene
from app.services.storage import storage_service
from app.services.mock_ai import generate_scene_svg


class ImageService:
    def __init__(self):
        self._client: Optional[OpenAI] = None

    @property
    def client(self) -> Optional[OpenAI]:
        if settings.is_mock_mode:
            return None
        if not self._client and settings.OPENAI_API_KEY:
            try:
                self._client = OpenAI(api_key=settings.OPENAI_API_KEY)
            except Exception as e:
                print(f"Warning: Could not init OpenAI client for ImageService: {e}")
                self._client = None
        return self._client

    async def generate_scene_image(self, story: Story, scene_number: int) -> Scene:
        """Generates visual artwork for a single scene in the storyboard."""
        scene = next((s for s in story.scenes if s.scene_number == scene_number), None)
        if not scene:
            raise ValueError(f"Scene {scene_number} not found in story {story.id}")

        img_dir = storage_service.get_story_images_dir(story.id)
        scene.image_status = "generating"

        # Check if we can use real DALL-E
        if not settings.is_mock_mode and self.client:
            try:
                response = self.client.images.generate(
                    model=settings.OPENAI_IMAGE_MODEL,
                    prompt=scene.image_prompt[:950],
                    size="1024x1024",
                    quality="standard",
                    n=1
                )
                image_url_remote = response.data[0].url
                # Download and save locally
                png_path = img_dir / f"scene_{scene_number:02d}.png"
                async with httpx.AsyncClient(timeout=30.0) as http_client:
                    r = await http_client.get(image_url_remote)
                    if r.status_code == 200:
                        with open(png_path, "wb") as f:
                            f.write(r.content)
                        scene.image_url = f"/data/images/{story.id}/scene_{scene_number:02d}.png"
                        scene.image_status = "completed"
                        storage_service.save_story(story)
                        return scene
            except Exception as e:
                print(f"DALL-E generation failed for scene {scene_number}: {e}. Falling back to styled SVG vector panel.")

        # Fallback to high-res dynamic SVG artwork
        svg_path = img_dir / f"scene_{scene_number:02d}.svg"
        generate_scene_svg(
            title=scene.title,
            concept=scene.learning_concept,
            scene_number=scene.scene_number,
            total_scenes=len(story.scenes),
            characters=scene.characters_present or [c.name for c in story.characters],
            visual_style=story.learner_profile.visual_style,
            output_path=svg_path,
            topic=story.topic
        )
        scene.image_url = f"/data/images/{story.id}/scene_{scene_number:02d}.svg"
        scene.image_status = "completed"
        storage_service.save_story(story)
        return scene

    async def generate_all_story_images(self, story: Story) -> Story:
        """Batch generates artwork for all scenes sequentially/progressively."""
        for scene in story.scenes:
            if scene.image_status != "completed" or not scene.image_url:
                try:
                    await self.generate_scene_image(story, scene.scene_number)
                except Exception as e:
                    print(f"Error generating visual for scene {scene.scene_number}: {e}")
                    scene.image_status = "failed"
        storage_service.save_story(story)
        return story


image_service = ImageService()
