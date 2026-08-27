import pytest
import xml.etree.ElementTree as ET
from fastapi.testclient import TestClient
from app.main import app
from app.models import LearnerProfile
from app.services.mock_ai import get_mock_story, get_mock_quiz, generate_scene_svg
from app.services.pdf import pdf_service
from app.services.storage import storage_service

client = TestClient(app)


def test_svg_validity_across_all_styles_and_topics():
    topics = [
        "How does photosynthesis work?",
        "QuickSort algorithm and recursion",
        "Explain neural networks and backpropagation",
        "What happens inside a black hole?",
        "Quantum superposition & wave functions",
        "Calculus derivatives & rate of change"
    ]
    styles = [
        "Educational Comic",
        "Storybook",
        "Cartoon",
        "Minimal Illustration"
    ]

    for topic in topics:
        for style in styles:
            for scene_num in [1, 2, 3, 4]:
                svg_content = generate_scene_svg(
                    title=f"Exploring {topic}",
                    concept=f"Concept {scene_num}",
                    scene_number=scene_num,
                    total_scenes=4,
                    characters=["Hero", "Guide"],
                    visual_style=style,
                    topic=topic
                )
                # Verify that SVG is 100% valid parseable XML without syntax or entity errors
                try:
                    root = ET.fromstring(svg_content)
                    assert root.tag.endswith("svg")
                except ET.ParseError as e:
                    pytest.fail(f"Invalid SVG generated for topic '{topic}', style '{style}', scene {scene_num}: {e}")


def test_story_adaptation_across_age_and_difficulty():
    age_groups = ["Ages 6–8", "Ages 9–12", "Ages 16–18", "Adult"]
    for age in age_groups:
        profile = LearnerProfile(
            age_group=age,
            difficulty="Advanced" if "Adult" in age or "16" in age else "Beginner",
            visual_style="Educational Comic",
            scenes_count=6
        )
        story = get_mock_story("QuickSort algorithm", profile)
        assert len(story.scenes) == 6
        assert len(story.characters) >= 2
        assert len(story.learning_objectives) >= 4
        assert story.summary is not None


def test_pdf_export_and_quiz_flow():
    profile = LearnerProfile(
        age_group="Ages 9–12",
        difficulty="Intermediate",
        visual_style="Storybook",
        scenes_count=6
    )
    story = get_mock_story("Photosynthesis", profile)
    storage_service.save_story(story)

    # 1. Test Quiz generation
    quiz = get_mock_quiz(story)
    assert len(quiz.questions) == 4
    for q in quiz.questions:
        assert len(q.options) >= 2
        assert 0 <= q.correct_answer_index < len(q.options)
        assert q.explanation is not None

    # 2. Test PDF export
    pdf_path = pdf_service.generate_storyboard_pdf(story)
    assert pdf_path.exists()
    assert pdf_path.stat().st_size > 1000
