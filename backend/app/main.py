import os
from pathlib import Path
from typing import List
from fastapi import FastAPI, HTTPException, BackgroundTasks, status
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse, JSONResponse

from app.config import settings
from app.models import (
    Story, StoryRequest, StoryListItem, Scene, Quiz
)
from app.services.storage import storage_service
from app.services.image import image_service
from app.services.tts import tts_service
from app.services.pdf import pdf_service
from app.services.llm import llm_service
from app.pipeline import story_pipeline

app = FastAPI(
    title=settings.APP_NAME,
    description="Production-grade API for generating adaptive educational storyboards",
    version="1.0.0"
)

# CORS configuration
origins = [
    "http://localhost:5173",
    "http://localhost:3000",
    "http://127.0.0.1:5173",
    "http://127.0.0.1:3000",
]
if settings.FRONTEND_URL and settings.FRONTEND_URL not in origins:
    origins.append(settings.FRONTEND_URL)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"] if settings.ENVIRONMENT == "development" else origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Mount static asset endpoints
app.mount("/data/images", StaticFiles(directory=str(settings.IMAGES_PATH)), name="images")
app.mount("/data/audio", StaticFiles(directory=str(settings.AUDIO_PATH)), name="audio")
app.mount("/data/exports", StaticFiles(directory=str(settings.EXPORTS_PATH)), name="exports")


@app.get("/api/health", tags=["System"])
async def health_check():
    return {
        "status": "healthy",
        "app_name": settings.APP_NAME,
        "environment": settings.ENVIRONMENT,
        "mock_mode": settings.is_mock_mode,
        "text_model": settings.OPENAI_TEXT_MODEL,
        "image_model": settings.OPENAI_IMAGE_MODEL,
        "tts_model": settings.OPENAI_TTS_MODEL,
    }


@app.post("/api/generate-story", response_model=Story, status_code=status.HTTP_201_CREATED, tags=["Story"])
async def generate_story(request: StoryRequest):
    """Initiates the end-to-end multi-stage storyboard generation pipeline."""
    try:
        story = await story_pipeline.execute_full_pipeline(request)
        return story
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Failed to generate story: {str(e)}"
        )


@app.get("/api/story/{story_id}", response_model=Story, tags=["Story"])
async def get_story(story_id: str):
    """Retrieves a generated story by its unique ID."""
    story = storage_service.get_story(story_id)
    if not story:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Story with ID '{story_id}' not found."
        )
    return story


@app.get("/api/stories", response_model=List[StoryListItem], tags=["Story"])
async def list_stories():
    """Lists recently generated stories for the user story history drawer."""
    return storage_service.list_stories()


@app.delete("/api/story/{story_id}", tags=["Story"])
async def delete_story(story_id: str):
    """Deletes a story and its generated assets."""
    success = storage_service.delete_story(story_id)
    return {"success": success, "message": f"Story {story_id} deleted."}


@app.post("/api/story/{story_id}/scene/{scene_number}/image", response_model=Scene, tags=["Assets"])
async def retry_scene_image(story_id: str, scene_number: int):
    """Retries or regenerates visual artwork for a specific scene."""
    story = storage_service.get_story(story_id)
    if not story:
        raise HTTPException(status_code=404, detail="Story not found.")
    try:
        scene = await image_service.generate_scene_image(story, scene_number)
        return scene
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to generate image: {str(e)}")


@app.post("/api/story/{story_id}/scene/{scene_number}/audio", response_model=Scene, tags=["Assets"])
async def retry_scene_audio(story_id: str, scene_number: int):
    """Retries or regenerates narration audio for a specific scene."""
    story = storage_service.get_story(story_id)
    if not story:
        raise HTTPException(status_code=404, detail="Story not found.")
    try:
        scene = await tts_service.generate_scene_audio(story, scene_number)
        return scene
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to generate audio: {str(e)}")


@app.get("/api/story/{story_id}/pdf", tags=["Export"])
async def download_story_pdf(story_id: str):
    """Generates and downloads a publication-quality educational storyboard PDF."""
    story = storage_service.get_story(story_id)
    if not story:
        raise HTTPException(status_code=404, detail="Story not found.")
    try:
        pdf_path = pdf_service.generate_storyboard_pdf(story)
        if not pdf_path.exists():
            raise HTTPException(status_code=500, detail="PDF creation failed.")
        filename = f"{story.title.replace(' ', '_').lower()}_storyboard.pdf"
        return FileResponse(
            path=str(pdf_path),
            filename=filename,
            media_type="application/pdf"
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error generating PDF: {str(e)}")


@app.post("/api/story/{story_id}/quiz", response_model=Quiz, tags=["Assessment"])
async def get_or_create_quiz(story_id: str):
    """Generates or retrieves an interactive 4-question quiz aligned to the story's learning objectives."""
    story = storage_service.get_story(story_id)
    if not story:
        raise HTTPException(status_code=404, detail="Story not found.")
    
    # Check if quiz already saved
    existing_quiz = storage_service.get_quiz(story_id)
    if existing_quiz:
        return existing_quiz

    try:
        quiz = await llm_service.generate_quiz(story)
        storage_service.save_quiz(quiz)
        return quiz
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to generate quiz: {str(e)}")


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host=settings.HOST, port=settings.PORT)
