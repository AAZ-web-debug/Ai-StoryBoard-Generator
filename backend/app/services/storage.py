import json
import os
import shutil
from pathlib import Path
from typing import List, Optional
from app.config import settings
from app.models import Story, StoryListItem, Quiz


class StorageService:
    def __init__(self):
        self.stories_dir: Path = settings.STORIES_PATH
        self.images_dir: Path = settings.IMAGES_PATH
        self.audio_dir: Path = settings.AUDIO_PATH
        self.exports_dir: Path = settings.EXPORTS_PATH

        for d in [self.stories_dir, self.images_dir, self.audio_dir, self.exports_dir]:
            d.mkdir(parents=True, exist_ok=True)

    def _story_path(self, story_id: str) -> Path:
        return self.stories_dir / f"story_{story_id}.json"

    def _quiz_path(self, story_id: str) -> Path:
        return self.stories_dir / f"quiz_{story_id}.json"

    def get_story_images_dir(self, story_id: str) -> Path:
        d = self.images_dir / story_id
        d.mkdir(parents=True, exist_ok=True)
        return d

    def get_story_audio_dir(self, story_id: str) -> Path:
        d = self.audio_dir / story_id
        d.mkdir(parents=True, exist_ok=True)
        return d

    def save_story(self, story: Story) -> Story:
        path = self._story_path(story.id)
        with open(path, "w", encoding="utf-8") as f:
            f.write(story.model_dump_json(indent=2))
        return story

    def get_story(self, story_id: str) -> Optional[Story]:
        path = self._story_path(story_id)
        if not path.exists():
            return None
        with open(path, "r", encoding="utf-8") as f:
            data = json.load(f)
            return Story.model_validate(data)

    def list_stories(self) -> List[StoryListItem]:
        items: List[StoryListItem] = []
        for file in self.stories_dir.glob("story_*.json"):
            try:
                with open(file, "r", encoding="utf-8") as f:
                    data = json.load(f)
                    story = Story.model_validate(data)
                    thumbnail = None
                    for sc in story.scenes:
                        if sc.image_url and sc.image_status == "completed":
                            thumbnail = sc.image_url
                            break
                    items.append(
                        StoryListItem(
                            id=story.id,
                            title=story.title,
                            topic=story.topic,
                            learner_profile=story.learner_profile,
                            scenes_count=len(story.scenes),
                            created_at=story.created_at,
                            thumbnail_url=thumbnail,
                            status=story.status.stage
                        )
                    )
            except Exception as e:
                print(f"Error loading story from {file}: {e}")
        # Sort newest first
        items.sort(key=lambda x: x.created_at, reverse=True)
        return items

    def save_quiz(self, quiz: Quiz) -> Quiz:
        path = self._quiz_path(quiz.story_id)
        with open(path, "w", encoding="utf-8") as f:
            f.write(quiz.model_dump_json(indent=2))
        return quiz

    def get_quiz(self, story_id: str) -> Optional[Quiz]:
        path = self._quiz_path(story_id)
        if not path.exists():
            return None
        with open(path, "r", encoding="utf-8") as f:
            data = json.load(f)
            return Quiz.model_validate(data)

    def delete_story(self, story_id: str) -> bool:
        path = self._story_path(story_id)
        if path.exists():
            path.unlink()
        quiz_p = self._quiz_path(story_id)
        if quiz_p.exists():
            quiz_p.unlink()
        img_d = self.images_dir / story_id
        if img_d.exists():
            shutil.rmtree(img_d, ignore_errors=True)
        aud_d = self.audio_dir / story_id
        if aud_d.exists():
            shutil.rmtree(aud_d, ignore_errors=True)
        return True


storage_service = StorageService()
