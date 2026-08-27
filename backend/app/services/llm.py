import os
import uuid
import datetime
import json
from typing import Optional, List
from openai import OpenAI
from app.config import settings
from app.models import (
    Story, StoryRequest, LearnerProfile, LearningObjective,
    Character, Scene, DialogueLine, SceneExplanation, GenerationStatus,
    Quiz, QuizQuestion
)
from app.prompts import (
    get_story_generation_system_prompt,
    get_story_generation_user_prompt,
    get_quiz_generation_prompt
)
from app.services.mock_ai import get_mock_story, get_mock_quiz


class LLMService:
    def __init__(self):
        self._openai_client: Optional[OpenAI] = None
        self._gemini_client = None

    @property
    def openai_client(self) -> Optional[OpenAI]:
        if not settings.OPENAI_API_KEY or "your_openai" in settings.OPENAI_API_KEY or "sk-test" in settings.OPENAI_API_KEY:
            return None
        if not self._openai_client:
            try:
                self._openai_client = OpenAI(api_key=settings.OPENAI_API_KEY)
            except Exception as e:
                print(f"Warning: Could not initialize OpenAI client: {e}")
        return self._openai_client

    @property
    def gemini_client(self):
        if not settings.GEMINI_API_KEY or "your_gemini" in settings.GEMINI_API_KEY:
            return None
        if not self._gemini_client:
            try:
                from google import genai
                self._gemini_client = genai.Client(api_key=settings.GEMINI_API_KEY)
            except Exception as e:
                print(f"Warning: Could not initialize Google Gemini client: {e}")
        return self._gemini_client

    async def generate_story(self, request: StoryRequest) -> Story:
        """Generates a structured educational story via Google Gemini, OpenAI Structured Outputs, or fallback generator."""
        if settings.is_mock_mode:
            return get_mock_story(request.topic, request.learner_profile)

        system_prompt = get_story_generation_system_prompt(
            age_group=request.learner_profile.age_group,
            difficulty=request.learner_profile.difficulty,
            visual_style=request.learner_profile.visual_style
        )
        user_prompt = get_story_generation_user_prompt(
            topic=request.topic,
            scenes_count=request.learner_profile.scenes_count,
            learning_goal=request.learner_profile.learning_goal
        )

        # 1. Try Google Gemini API if configured
        if self.gemini_client:
            try:
                from google.genai import types
                combined_prompt = f"{system_prompt}\n\nUser Request:\n{user_prompt}"
                response = self.gemini_client.models.generate_content(
                    model=settings.GEMINI_MODEL or "gemini-2.5-flash",
                    contents=combined_prompt,
                    config=types.GenerateContentConfig(
                        response_mime_type="application/json",
                        response_schema=Story,
                        temperature=0.7
                    )
                )
                if response.text:
                    data = json.loads(response.text)
                    story = Story.model_validate(data)
                    story_id = str(uuid.uuid4())[:8]
                    now = datetime.datetime.now(datetime.timezone.utc).isoformat()
                    story.id = story_id
                    story.topic = request.topic
                    story.learner_profile = request.learner_profile
                    story.created_at = now
                    story.updated_at = now
                    story.status = GenerationStatus(
                        stage="queued",
                        progress_percent=10,
                        current_step_label="Gemini story structured successfully",
                        completed_steps=["01 — Concept Analysis", "02 — Learning Goals", "03 — Character Definition", "04 — Story Arc"]
                    )
                    return story
            except Exception as e:
                print(f"Gemini generation error: {e}. Trying secondary or fallback.")

        # 2. Try OpenAI API if configured
        if self.openai_client:
            try:
                completion = self.openai_client.beta.chat.completions.parse(
                    model=settings.OPENAI_TEXT_MODEL,
                    messages=[
                        {"role": "system", "content": system_prompt},
                        {"role": "user", "content": user_prompt}
                    ],
                    response_format=Story,
                    temperature=0.7,
                )
                story: Story = completion.choices[0].message.parsed
                if story:
                    story_id = str(uuid.uuid4())[:8]
                    now = datetime.datetime.now(datetime.timezone.utc).isoformat()
                    story.id = story_id
                    story.topic = request.topic
                    story.learner_profile = request.learner_profile
                    story.created_at = now
                    story.updated_at = now
                    story.status = GenerationStatus(
                        stage="queued",
                        progress_percent=10,
                        current_step_label="Story structure generated",
                        completed_steps=["01 — Understanding the concept", "02 — Defining learning goals", "03 — Creating characters", "04 — Writing the story"]
                    )
                    return story
            except Exception as e:
                print(f"OpenAI LLM generation encountered error: {e}.")

        # 3. Use high-fidelity pedagogical generator
        return get_mock_story(request.topic, request.learner_profile)

    async def generate_quiz(self, story: Story) -> Quiz:
        """Generates an aligned 4-question quiz based on the story's learning objectives."""
        if settings.is_mock_mode:
            return get_mock_quiz(story)

        scenes_raw = [s.model_dump() for s in story.scenes]
        prompt = get_quiz_generation_prompt(
            story_title=story.title,
            topic=story.topic,
            age_group=story.learner_profile.age_group,
            learning_summary=story.learning_summary,
            scenes=scenes_raw
        )

        if self.gemini_client:
            try:
                from google.genai import types
                response = self.gemini_client.models.generate_content(
                    model=settings.GEMINI_MODEL or "gemini-2.5-flash",
                    contents=prompt,
                    config=types.GenerateContentConfig(
                        response_mime_type="application/json",
                        response_schema=Quiz,
                        temperature=0.4
                    )
                )
                if response.text:
                    data = json.loads(response.text)
                    quiz = Quiz.model_validate(data)
                    quiz.story_id = story.id
                    quiz.story_title = story.title
                    return quiz
            except Exception as e:
                print(f"Gemini quiz generation error: {e}")

        if self.openai_client:
            try:
                completion = self.openai_client.beta.chat.completions.parse(
                    model=settings.OPENAI_TEXT_MODEL,
                    messages=[
                        {"role": "system", "content": "You are an educational quiz generation expert."},
                        {"role": "user", "content": prompt}
                    ],
                    response_format=Quiz,
                    temperature=0.4,
                )
                quiz: Quiz = completion.choices[0].message.parsed
                if quiz:
                    quiz.story_id = story.id
                    quiz.story_title = story.title
                    return quiz
            except Exception as e:
                print(f"OpenAI quiz generation encountered error: {e}.")

        return get_mock_quiz(story)


llm_service = LLMService()
