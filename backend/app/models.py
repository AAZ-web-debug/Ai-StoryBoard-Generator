from typing import List, Optional, Literal
from pydantic import BaseModel, Field, field_validator


class LearnerProfile(BaseModel):
    age_group: str = Field(
        default="Ages 9–12",
        description="Target age category: Ages 6–8, Ages 9–12, Ages 13–15, Ages 16–18, College, Adult"
    )
    difficulty: Literal["Beginner", "Intermediate", "Advanced"] = Field(
        default="Beginner",
        description="Complexity level of explanations"
    )
    visual_style: Literal["Educational Comic", "Storybook", "Cartoon", "Minimal Illustration"] = Field(
        default="Educational Comic",
        description="Visual illustration aesthetic"
    )
    scenes_count: int = Field(
        default=6,
        ge=4,
        le=10,
        description="Target number of scenes (4-10)"
    )
    learning_goal: Optional[str] = Field(
        default=None,
        description="Specific takeaway or customized learning outcome"
    )


class StoryRequest(BaseModel):
    topic: str = Field(..., min_length=2, max_length=300, description="Educational topic or question")
    learner_profile: LearnerProfile = Field(default_factory=LearnerProfile)

    @field_validator("topic")
    @classmethod
    def validate_topic(cls, v: str) -> str:
        stripped = v.strip()
        if len(stripped) < 2:
            raise ValueError("Topic must be at least 2 characters long (excluding whitespace).")
        return stripped


class Character(BaseModel):
    id: str = Field(..., description="Unique slug or identifier")
    name: str = Field(..., description="Character name")
    role: str = Field(..., description="Narrative role (e.g., Protagonist, Guide, Antagonist, Catalyst)")
    personality: str = Field(..., description="Character personality and tone")
    appearance: str = Field(..., description="Physical details and distinguishing features")
    clothing: str = Field(..., description="Clothing and visual accessories")
    color_palette: List[str] = Field(default_factory=list, description="Primary visual colors (e.g. ['#3B82F6', '#10B981'])")
    visual_prompt_identity: str = Field(
        ...,
        description="Strict visual token definition to repeat across DALL-E image prompts for character consistency"
    )
    teaching_role: str = Field(..., description="How this character embodies or explains educational concepts")


class LearningObjective(BaseModel):
    id: str = Field(..., description="Identifier (e.g. obj_1)")
    concept: str = Field(..., description="Core concept name")
    description: str = Field(..., description="Detailed learning objective statement")
    bloom_level: Optional[str] = Field(default="Understand", description="Bloom's taxonomy level: Remember, Understand, Apply, Analyze")


class DialogueLine(BaseModel):
    speaker: str = Field(..., description="Name of character speaking")
    text: str = Field(..., description="Spoken dialogue line")
    emotion: Optional[str] = Field(default="curious", description="Emotional delivery tag")


class SceneExplanation(BaseModel):
    what_is_happening: str = Field(..., description="Brief summary of narrative action")
    concept_learned: str = Field(..., description="Underlying scientific/educational mechanism")
    why_it_matters: str = Field(..., description="Real-world context or significance")
    key_takeaway: str = Field(..., description="One-sentence memorable takeaway")


class Scene(BaseModel):
    scene_number: int = Field(..., ge=1, le=12, description="Sequential panel number")
    title: str = Field(..., description="Catchy descriptive scene title")
    learning_concept: str = Field(..., description="Target educational concept for this panel")
    purpose: str = Field(..., description="Pedagogical objective of the scene")
    narration: str = Field(..., description="Voiceover narration text")
    dialogue: List[DialogueLine] = Field(default_factory=list, description="Character speech exchanges")
    visual_description: str = Field(..., description="Detailed scene environment and layout description")
    image_prompt: str = Field(..., description="Final cohesive image generation prompt")
    characters_present: List[str] = Field(default_factory=list, description="List of character names appearing in this scene")
    explanation: SceneExplanation = Field(..., description="Deep-dive educational breakdown")
    image_url: Optional[str] = Field(default=None, description="Path or URL to generated panel artwork")
    audio_url: Optional[str] = Field(default=None, description="Path or URL to synthesized narration audio")
    image_status: Literal["pending", "generating", "completed", "failed"] = Field(
        default="pending",
        description="Current visual generation status"
    )
    audio_status: Literal["pending", "generating", "completed", "failed"] = Field(
        default="pending",
        description="Current narration audio status"
    )


class GenerationStatus(BaseModel):
    stage: Literal[
        "queued",
        "analyzing",
        "creating_characters",
        "writing_story",
        "creating_scenes",
        "generating_images",
        "generating_audio",
        "assembling",
        "completed",
        "failed"
    ] = Field(default="queued")
    progress_percent: int = Field(default=0, ge=0, le=100)
    current_step_label: str = Field(default="Initializing storyboard pipeline...")
    completed_steps: List[str] = Field(default_factory=list)
    error: Optional[str] = None


class Story(BaseModel):
    id: str = Field(..., description="Unique story UUID")
    title: str = Field(..., description="Story title")
    topic: str = Field(..., description="Original user topic input")
    learner_profile: LearnerProfile = Field(..., description="Learner configuration used")
    summary: str = Field(..., description="Brief overarching story synopsis")
    learning_objectives: List[LearningObjective] = Field(default_factory=list)
    characters: List[Character] = Field(default_factory=list)
    scenes: List[Scene] = Field(default_factory=list)
    learning_summary: List[str] = Field(default_factory=list, description="Bullet takeaways for 'What You Learned'")
    status: GenerationStatus = Field(default_factory=GenerationStatus)
    created_at: str = Field(..., description="ISO 8601 creation timestamp")
    updated_at: str = Field(..., description="ISO 8601 last modified timestamp")
    error_message: Optional[str] = None


class QuizQuestion(BaseModel):
    id: str = Field(..., description="Question ID")
    type: Literal["multiple_choice", "true_false"] = Field(default="multiple_choice")
    question: str = Field(..., description="Question text")
    options: List[str] = Field(..., min_length=2, description="Selectable answers")
    correct_answer_index: int = Field(..., ge=0, description="0-indexed correct option")
    explanation: str = Field(..., description="Educational explanation for why the answer is correct")
    concept_tested: str = Field(..., description="Related learning objective or concept")


class Quiz(BaseModel):
    story_id: str
    story_title: str
    questions: List[QuizQuestion] = Field(default_factory=list)


class StoryListItem(BaseModel):
    id: str
    title: str
    topic: str
    learner_profile: LearnerProfile
    scenes_count: int
    created_at: str
    thumbnail_url: Optional[str] = None
    status: str
