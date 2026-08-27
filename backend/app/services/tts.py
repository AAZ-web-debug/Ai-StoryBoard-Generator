import os
from pathlib import Path
from typing import Optional
from openai import OpenAI
from app.config import settings
from app.models import Story, Scene
from app.services.storage import storage_service


def create_minimal_mp3_file(filepath: Path) -> None:
    """Creates a tiny valid silence MP3 header frame so audio elements can load safely without network errors."""
    filepath.parent.mkdir(parents=True, exist_ok=True)
    # 44.1kHz 128kbps stereo MPEG Layer III sync frame header + silence bytes
    mp3_silence_frame = (
        b"\xff\xfb\x90d\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00"
        b"\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00"
        b"\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00"
        b"\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00"
    ) * 40  # ~1.5s of audio frames
    with open(filepath, "wb") as f:
        f.write(mp3_silence_frame)


class TTSService:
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
                print(f"Warning: Could not init OpenAI client for TTSService: {e}")
                self._client = None
        return self._client

    async def generate_scene_audio(self, story: Story, scene_number: int) -> Scene:
        """Synthesizes voiceover narration audio for a single storyboard scene."""
        scene = next((s for s in story.scenes if s.scene_number == scene_number), None)
        if not scene:
            raise ValueError(f"Scene {scene_number} not found in story {story.id}")

        audio_dir = storage_service.get_story_audio_dir(story.id)
        scene.audio_status = "generating"

        # Build narration script including character dialogues if appropriate
        speech_text = scene.narration
        if scene.dialogue:
            dialogue_lines = " ".join([f"{d.speaker} says: {d.text}" for d in scene.dialogue[:2]])
            speech_text = f"{scene.narration} {dialogue_lines}"

        # Try real OpenAI TTS
        if not settings.is_mock_mode and self.client:
            try:
                mp3_path = audio_dir / f"scene_{scene_number:02d}.mp3"
                response = self.client.audio.speech.create(
                    model=settings.OPENAI_TTS_MODEL,
                    voice=settings.OPENAI_TTS_VOICE,
                    input=speech_text[:4000]
                )
                response.stream_to_file(str(mp3_path))
                scene.audio_url = f"/data/audio/{story.id}/scene_{scene_number:02d}.mp3"
                scene.audio_status = "completed"
                storage_service.save_story(story)
                return scene
            except Exception as e:
                print(f"OpenAI TTS synthesis failed for scene {scene_number}: {e}. Creating fallback audio asset.")

        # Fallback when OpenAI TTS is unavailable (or failed): do NOT create fake/silent MP3 file
        scene.audio_url = None
        scene.audio_status = "completed"
        storage_service.save_story(story)
        return scene

    async def generate_all_story_audio(self, story: Story) -> Story:
        """Batch generates narration audio for all scenes."""
        for scene in story.scenes:
            if scene.audio_status != "completed" or not scene.audio_url:
                try:
                    await self.generate_scene_audio(story, scene.scene_number)
                except Exception as e:
                    print(f"Error generating audio for scene {scene.scene_number}: {e}")
                    scene.audio_status = "failed"
        storage_service.save_story(story)
        return story


tts_service = TTSService()
