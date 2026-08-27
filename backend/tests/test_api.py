import pytest
from fastapi.testclient import TestClient
from app.main import app
from app.config import settings

client = TestClient(app)


def test_health_check():
    response = client.get("/api/health")
    assert response.status_code == 200
    data = response.json()
    assert data["status"] == "healthy"
    assert "mock_mode" in data


def test_story_request_validation():
    # Empty topic should fail validation
    response = client.post("/api/generate-story", json={"topic": ""})
    assert response.status_code == 422


def test_story_generation_and_workflow():
    payload = {
        "topic": "How does photosynthesis work?",
        "learner_profile": {
            "age_group": "Ages 9–12",
            "difficulty": "Beginner",
            "visual_style": "Educational Comic",
            "scenes_count": 6
        }
    }
    
    # 1. Generate Story
    response = client.post("/api/generate-story", json=payload)
    assert response.status_code == 201
    story = response.json()
    
    assert "id" in story
    story_id = story["id"]
    assert len(story["characters"]) >= 2
    assert len(story["scenes"]) == 6
    assert story["status"]["stage"] == "completed"
    assert len(story["learning_summary"]) >= 3

    # Check each scene has required fields
    for sc in story["scenes"]:
        assert sc["scene_number"] >= 1
        assert len(sc["title"]) > 0
        assert len(sc["learning_concept"]) > 0
        assert len(sc["narration"]) > 0
        assert sc["explanation"]["what_is_happening"]
        assert sc["audio_status"] == "completed"
        assert sc["audio_url"] is None or sc["audio_url"].startswith("/data/audio/")

    # 2. Fetch Story by ID
    get_res = client.get(f"/api/story/{story_id}")
    assert get_res.status_code == 200
    assert get_res.json()["id"] == story_id

    # 3. List Stories
    list_res = client.get("/api/stories")
    assert list_res.status_code == 200
    stories_list = list_res.json()
    assert any(s["id"] == story_id for s in stories_list)

    # 4. Retry Scene Image
    img_res = client.post(f"/api/story/{story_id}/scene/1/image")
    assert img_res.status_code == 200
    assert img_res.json()["image_status"] == "completed"

    # 5. Retry Scene Audio
    aud_res = client.post(f"/api/story/{story_id}/scene/1/audio")
    assert aud_res.status_code == 200
    assert aud_res.json()["audio_status"] == "completed"

    # 6. Generate & Fetch Quiz
    quiz_res = client.post(f"/api/story/{story_id}/quiz")
    assert quiz_res.status_code == 200
    quiz_data = quiz_res.json()
    assert quiz_data["story_id"] == story_id
    assert len(quiz_data["questions"]) == 4

    # 7. Generate PDF
    pdf_res = client.get(f"/api/story/{story_id}/pdf")
    assert pdf_res.status_code == 200
    assert pdf_res.headers["content-type"] == "application/pdf"
    assert len(pdf_res.content) > 1000


def test_audio_modes_and_fallback():
    """Verify that when OpenAI TTS is unavailable, audio_url is None and audio_status is completed."""
    from app.services.tts import tts_service
    from app.models import Story, Scene, LearnerProfile, SceneExplanation
    import datetime, uuid

    story = Story(
        id=str(uuid.uuid4())[:8],
        title="Audio Fallback Test",
        topic="Testing TTS",
        learner_profile=LearnerProfile(),
        summary="Testing audio fallback mode",
        scenes=[
            Scene(
                scene_number=1,
                title="Scene 1",
                learning_concept="Concept A",
                purpose="Testing purpose",
                narration="This is test narration.",
                visual_description="Test visual",
                image_prompt="Test prompt",
                explanation=SceneExplanation(
                    what_is_happening="Action",
                    concept_learned="Concept",
                    why_it_matters="Matters",
                    key_takeaway="Takeaway"
                )
            )
        ],
        created_at=datetime.datetime.now(datetime.timezone.utc).isoformat(),
        updated_at=datetime.datetime.now(datetime.timezone.utc).isoformat(),
    )

    # In mock/fallback mode (no OpenAI API key), generate_scene_audio must NOT create a silent dummy MP3 file
    import asyncio
    updated_scene = asyncio.run(tts_service.generate_scene_audio(story, 1))
    assert updated_scene.audio_status == "completed"
    assert updated_scene.audio_url is None, "Expected audio_url to be None when OpenAI TTS is unavailable"

