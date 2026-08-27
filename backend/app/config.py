import os
from pathlib import Path
from pydantic_settings import BaseSettings, SettingsConfigDict

# Resolve base directories
BACKEND_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BACKEND_DIR / "data"
STORIES_DIR = DATA_DIR / "stories"
IMAGES_DIR = DATA_DIR / "images"
AUDIO_DIR = DATA_DIR / "audio"
EXPORTS_DIR = DATA_DIR / "exports"

# Ensure directories exist
for directory in [DATA_DIR, STORIES_DIR, IMAGES_DIR, AUDIO_DIR, EXPORTS_DIR]:
    directory.mkdir(parents=True, exist_ok=True)


class Settings(BaseSettings):
    # App config
    APP_NAME: str = "AI Storyboard Generator"
    ENVIRONMENT: str = "development"
    PORT: int = 8000
    HOST: str = "0.0.0.0"
    FRONTEND_URL: str = "http://localhost:5173"

    # OpenAI configuration
    OPENAI_API_KEY: str = ""
    OPENAI_TEXT_MODEL: str = "gpt-4o-mini"
    OPENAI_IMAGE_MODEL: str = "dall-e-3"
    OPENAI_TTS_MODEL: str = "tts-1"
    OPENAI_TTS_VOICE: str = "alloy"

    # Google Gemini configuration
    GEMINI_API_KEY: str = ""
    GEMINI_MODEL: str = "gemini-2.5-flash"

    # Mock mode flag
    USE_MOCK_AI: bool = False

    # Directories
    BASE_DIR: Path = BACKEND_DIR
    DATA_PATH: Path = DATA_DIR
    STORIES_PATH: Path = STORIES_DIR
    IMAGES_PATH: Path = IMAGES_DIR
    AUDIO_PATH: Path = AUDIO_DIR
    EXPORTS_PATH: Path = EXPORTS_DIR

    model_config = SettingsConfigDict(
        env_file=str(BACKEND_DIR / ".env"),
        env_file_encoding="utf-8",
        extra="ignore"
    )

    @property
    def is_mock_mode(self) -> bool:
        if self.USE_MOCK_AI:
            return True
        has_openai = bool(self.OPENAI_API_KEY.strip() and self.OPENAI_API_KEY.strip() != "your_openai_api_key_here" and "sk-test" not in self.OPENAI_API_KEY)
        has_gemini = bool(self.GEMINI_API_KEY.strip() and self.GEMINI_API_KEY.strip() != "your_gemini_api_key_here")
        return not (has_openai or has_gemini)


settings = Settings()
