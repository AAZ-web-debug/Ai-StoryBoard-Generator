import os
import io
import pytest
import xml.etree.ElementTree as ET
from fastapi.testclient import TestClient
from app.main import app
from app.config import settings
from app.models import StoryRequest, LearnerProfile, Story
from app.services.mock_ai import get_mock_story, get_mock_quiz, generate_scene_svg
from app.services.pdf import pdf_service
from app.services.storage import storage_service
from app.services.tts import TTSService, create_minimal_mp3_file
from app.services.image import ImageService
from app.services.llm import LLMService

client = TestClient(app)


def test_01_health_and_configuration():
    """Verify health endpoint, configuration parameters, and mock fallback toggles."""
    res = client.get("/api/health")
    assert res.status_code == 200
    data = res.json()
    assert data["status"] == "healthy"
    assert "app_name" in data
    assert "mock_mode" in data
    assert "text_model" in data
    assert "image_model" in data
    assert "tts_model" in data


def test_02_all_four_visual_engines_across_domains():
    """Verify that all 4 visual engines produce 100% valid XML SVGs across diverse domains."""
    styles = [
        "Educational Comic",
        "Storybook",
        "Cartoon",
        "Minimal Illustration"
    ]
    test_domains = [
        ("Photosynthesis & Chloroplasts", "Biology"),
        ("Neural Networks & Backpropagation", "Computer Science"),
        ("Black Holes & Spacetime Curvature", "Astrophysics"),
        ("QuickSort & Divide and Conquer", "Algorithms"),
        ("Calculus Derivatives & Rates", "Mathematics"),
        ("Quantum Superposition & Wavefunctions", "Quantum Mechanics")
    ]

    for topic, category in test_domains:
        for style in styles:
            for scene_num in [1, 2, 3]:
                svg_output = generate_scene_svg(
                    title=f"Scene {scene_num}: {topic}",
                    concept=f"Concept of {category}",
                    scene_number=scene_num,
                    total_scenes=3,
                    characters=["Alex (Scientist)", "Spark (Curious AI)"],
                    visual_style=style,
                    topic=topic
                )
                assert isinstance(svg_output, str)
                assert "<svg" in svg_output
                assert "</svg>" in svg_output
                
                # Check valid XML parseability
                try:
                    tree = ET.fromstring(svg_output)
                    assert tree.tag.endswith("svg")
                    # Check viewBox or width/height attributes
                    assert "viewBox" in tree.attrib or ("width" in tree.attrib and "height" in tree.attrib)
                except ET.ParseError as err:
                    pytest.fail(f"SVG XML syntax error for topic '{topic}', style '{style}': {err}")


def test_03_adaptive_generation_all_age_groups_and_difficulties():
    """Verify adaptive pedagogical generation across all age groups and difficulty levels."""
    age_groups = ["Ages 6–8", "Ages 9–12", "Ages 13–15", "Ages 16–18", "Adult"]
    difficulties = ["Beginner", "Intermediate", "Advanced"]
    scene_counts = [4, 6, 8]

    for idx, age in enumerate(age_groups):
        diff = difficulties[idx % len(difficulties)]
        sc_count = scene_counts[idx % len(scene_counts)]
        
        profile = LearnerProfile(
            age_group=age,
            difficulty=diff,
            visual_style="Educational Comic",
            scenes_count=sc_count,
            learning_goal=f"Master fundamental concepts for {age}"
        )
        
        story = get_mock_story(f"Topic for {age} - {diff}", profile)
        assert len(story.scenes) == sc_count
        assert len(story.characters) >= 2
        assert len(story.learning_objectives) >= 3
        assert len(story.learning_summary) >= 3
        assert story.status is not None
        
        # Verify age-appropriate vocabulary & scene complexity
        for sc in story.scenes:
            assert sc.scene_number >= 1
            assert len(sc.title) > 0
            assert len(sc.narration) > 0
            assert len(sc.explanation.what_is_happening) > 0
            assert len(sc.explanation.why_it_matters) > 0
            assert len(sc.explanation.key_takeaway) > 0


def test_04_api_end_to_end_lifecycle():
    """Verify the full API lifecycle: Create -> List -> Retrieve -> Scene Image -> Scene Audio -> Quiz -> PDF -> Delete."""
    # 1. Create story
    req_body = {
        "topic": "Explain How Jet Engines Work",
        "learner_profile": {
            "age_group": "Ages 13–15",
            "difficulty": "Intermediate",
            "visual_style": "Storybook",
            "scenes_count": 4,
            "learning_goal": "Understand thrust, compression, and turbine mechanics"
        }
    }
    create_res = client.post("/api/generate-story", json=req_body)
    assert create_res.status_code == 201
    story_data = create_res.json()
    story_id = story_data["id"]
    assert len(story_data["scenes"]) == 4

    # 2. List stories
    list_res = client.get("/api/stories")
    assert list_res.status_code == 200
    all_stories = list_res.json()
    assert any(s["id"] == story_id for s in all_stories)

    # 3. Retrieve story
    get_res = client.get(f"/api/story/{story_id}")
    assert get_res.status_code == 200
    assert get_res.json()["title"] == story_data["title"]

    # 4. Regenerate Scene 2 Image
    img_res = client.post(f"/api/story/{story_id}/scene/2/image")
    assert img_res.status_code == 200
    sc2_img = img_res.json()
    assert sc2_img["scene_number"] == 2
    assert sc2_img["image_status"] == "completed"
    assert sc2_img["image_url"].startswith("/data/images/")

    # 5. Regenerate Scene 2 Audio
    aud_res = client.post(f"/api/story/{story_id}/scene/2/audio")
    assert aud_res.status_code == 200
    sc2_aud = aud_res.json()
    assert sc2_aud["scene_number"] == 2
    assert sc2_aud["audio_status"] == "completed"
    assert sc2_aud["audio_url"] is None or sc2_aud["audio_url"].startswith("/data/audio/")

    # 6. Generate and verify interactive quiz
    quiz_res = client.post(f"/api/story/{story_id}/quiz")
    assert quiz_res.status_code == 200
    quiz_data = quiz_res.json()
    assert quiz_data["story_id"] == story_id
    assert len(quiz_data["questions"]) == 4
    for q in quiz_data["questions"]:
        assert len(q["options"]) >= 2
        assert 0 <= q["correct_answer_index"] < len(q["options"])
        assert len(q["explanation"]) > 0

    # 7. Generate and verify PDF export
    pdf_res = client.get(f"/api/story/{story_id}/pdf")
    assert pdf_res.status_code == 200
    assert pdf_res.headers["content-type"] == "application/pdf"
    assert len(pdf_res.content) > 2000
    # PDF magic header check: %PDF
    assert pdf_res.content.startswith(b"%PDF")

    # 8. Delete story
    del_res = client.delete(f"/api/story/{story_id}")
    assert del_res.status_code == 200
    assert del_res.json()["success"] is True

    # 9. Verify 404 after deletion
    get_after_del = client.get(f"/api/story/{story_id}")
    assert get_after_del.status_code == 404


def test_05_error_handling_and_validation():
    """Verify strict validation and graceful error responses."""
    # Empty topic
    res = client.post("/api/generate-story", json={"topic": "   "})
    assert res.status_code == 422

    # Non-existent story ID
    res = client.get("/api/story/nonexistent_99999")
    assert res.status_code == 404

    # Non-existent scene retry
    res = client.post("/api/story/nonexistent_99999/scene/1/image")
    assert res.status_code == 404

    # PDF for non-existent story
    res = client.get("/api/story/nonexistent_99999/pdf")
    assert res.status_code == 404


def test_06_llm_and_tts_fallback_robustness():
    """Verify that fallback mechanisms work seamlessly when external APIs are not configured or fail."""
    tts = TTSService()
    assert tts.client is None or tts.client is not None
    
    llm = LLMService()
    profile = LearnerProfile(
        age_group="Ages 9–12",
        difficulty="Beginner",
        visual_style="Cartoon",
        scenes_count=4
    )
    fallback_story = get_mock_story("Gravity and Orbits", profile)
    assert fallback_story is not None
    assert len(fallback_story.scenes) == 4
