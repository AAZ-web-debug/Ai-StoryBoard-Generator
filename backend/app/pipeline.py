import asyncio
import datetime
from app.models import Story, StoryRequest, GenerationStatus
from app.services.llm import llm_service
from app.services.image import image_service
from app.services.tts import tts_service
from app.services.storage import storage_service


class StoryPipeline:
    async def execute_full_pipeline(self, request: StoryRequest) -> Story:
        """Orchestrates the end-to-end multi-stage AI Storyboard creation pipeline."""
        now = datetime.datetime.now(datetime.timezone.utc).isoformat()
        
        # Stage 0: Initialization
        initial_status = GenerationStatus(
            stage="analyzing",
            progress_percent=10,
            current_step_label="01 — Understanding the concept",
            completed_steps=[]
        )

        # Stage 1-4: Structured Story Generation via LLM / Mock
        try:
            story = await llm_service.generate_story(request)
            story.status = GenerationStatus(
                stage="creating_characters",
                progress_percent=30,
                current_step_label="03 — Creating character bible & visual tokens",
                completed_steps=[
                    "01 — Understanding the concept",
                    "02 — Defining learning goals"
                ]
            )
            storage_service.save_story(story)
            # Brief pause for smooth UX transition
            await asyncio.sleep(0.3)

            # Stage 5: Writing scenes
            story.status.stage = "creating_scenes"
            story.status.progress_percent = 50
            story.status.current_step_label = "05 — Designing storyboard scenes"
            story.status.completed_steps.extend([
                "03 — Creating character bible & visual tokens",
                "04 — Writing the narrative & dialogue"
            ])
            storage_service.save_story(story)
            await asyncio.sleep(0.3)

            # Stage 6: Image generation
            story.status.stage = "generating_images"
            story.status.progress_percent = 70
            story.status.current_step_label = "07 — Illustrating scene panels"
            story.status.completed_steps.append("06 — Creating visual directions")
            storage_service.save_story(story)

            # Generate scene artworks
            await image_service.generate_all_story_images(story)

            # Stage 7: Narration audio generation
            story.status.stage = "generating_audio"
            story.status.progress_percent = 88
            story.status.current_step_label = "08 — Recording narration audio"
            story.status.completed_steps.append("07 — Illustrating scene panels")
            storage_service.save_story(story)

            # Generate scene audios
            await tts_service.generate_all_story_audio(story)

            # Stage 8: Assembling & Completion
            story.status.stage = "completed"
            story.status.progress_percent = 100
            story.status.current_step_label = "09 — Assembling storyboard"
            story.status.completed_steps.extend([
                "08 — Recording narration audio",
                "09 — Assembling storyboard"
            ])
            story.updated_at = datetime.datetime.now(datetime.timezone.utc).isoformat()
            storage_service.save_story(story)
            return story

        except Exception as e:
            print(f"Pipeline execution error: {e}")
            fallback_story = storage_service.get_story(story.id) if 'story' in locals() and story else None
            if fallback_story:
                fallback_story.status.stage = "failed"
                fallback_story.status.error = "An error occurred while generating the storyboard. You can retry generating."
                fallback_story.error_message = str(e)
                storage_service.save_story(fallback_story)
                return fallback_story
            raise e


story_pipeline = StoryPipeline()
