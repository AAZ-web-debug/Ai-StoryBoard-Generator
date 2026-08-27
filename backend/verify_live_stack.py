import httpx
import sys
import json
import xml.etree.ElementTree as ET

BACKEND_URL = "http://127.0.0.1:8000"
FRONTEND_URL = "http://localhost:5173"

def run_live_verification():
    print("=" * 60)
    print("STARTING COMPLETE LIVE STACK VERIFICATION")
    print("=" * 60)

    # 1. Health & Config Verification
    print("\n[1] Verifying Backend Health & Environment Configuration...")
    with httpx.Client(base_url=BACKEND_URL, timeout=30.0) as client:
        res = client.get("/api/health")
        assert res.status_code == 200, f"Health check failed: {res.status_code}"
        health = res.json()
        print(f" -> Health OK: App={health['app_name']}, MockMode={health['mock_mode']}, Status={health['status']}")

        # 2. Frontend HTML & Asset Verification
        print("\n[2] Verifying Frontend Dev Server...")
        res_fe = httpx.get(FRONTEND_URL, timeout=10.0)
        assert res_fe.status_code == 200, f"Frontend check failed: {res_fe.status_code}"
        assert "Storyboard" in res_fe.text or "root" in res_fe.text
        print(" -> Frontend server running and serving root HTML successfully.")

        # 3. Test Adaptive Story Generation across 4 Visual Engines & Profiles
        test_profiles = [
            {
                "name": "Educational Comic - Photosynthesis (Ages 9-12)",
                "payload": {
                    "topic": "Photosynthesis and Plant Food",
                    "learner_profile": {
                        "age_group": "Ages 9–12",
                        "difficulty": "Beginner",
                        "visual_style": "Educational Comic",
                        "scenes_count": 6,
                        "learning_goal": "Understand chloroplasts, light energy, and glucose"
                    }
                }
            },
            {
                "name": "Storybook - Quantum Physics (Ages 16-18)",
                "payload": {
                    "topic": "Quantum Superposition & Wavefunctions",
                    "learner_profile": {
                        "age_group": "Ages 16–18",
                        "difficulty": "Intermediate",
                        "visual_style": "Storybook",
                        "scenes_count": 4,
                        "learning_goal": "Understand state vectors and probability amplitudes"
                    }
                }
            },
            {
                "name": "Cartoon - QuickSort Algorithm (Ages 6-8)",
                "payload": {
                    "topic": "QuickSort and Sorting Numbers",
                    "learner_profile": {
                        "age_group": "Ages 6–8",
                        "difficulty": "Beginner",
                        "visual_style": "Cartoon",
                        "scenes_count": 4,
                        "learning_goal": "Understand splitting numbers into smaller and bigger"
                    }
                }
            },
            {
                "name": "Minimal Illustration - Neural Networks (Adult)",
                "payload": {
                    "topic": "Neural Networks and Backpropagation",
                    "learner_profile": {
                        "age_group": "Adult",
                        "difficulty": "Advanced",
                        "visual_style": "Minimal Illustration",
                        "scenes_count": 6,
                        "learning_goal": "Understand gradient descent and weight optimization"
                    }
                }
            }
        ]

        generated_stories = []

        print("\n[3] Testing Adaptive Story Generation & Visual Engines...")
        for tp in test_profiles:
            print(f" -> Generating '{tp['name']}'...")
            gen_res = client.post("/api/generate-story", json=tp["payload"])
            assert gen_res.status_code == 201, f"Failed to generate {tp['name']}: {gen_res.text}"
            story = gen_res.json()
            assert story["id"], "Missing story ID"
            assert len(story["scenes"]) == tp["payload"]["learner_profile"]["scenes_count"]
            assert len(story["characters"]) >= 2
            assert len(story["learning_objectives"]) >= 3
            assert len(story["learning_summary"]) >= 3
            print(f"    [PASS] Story created with ID: {story['id']}, Scenes: {len(story['scenes'])}, Style: {story['learner_profile']['visual_style']}")
            
            # Verify static asset URLs for each scene
            for sc in story["scenes"]:
                assert sc["image_url"], f"Missing image URL for scene {sc['scene_number']}"
                
                # Fetch SVG artwork to ensure valid 200 HTTP response and parseable XML
                img_res = client.get(sc["image_url"])
                assert img_res.status_code == 200, f"Failed to fetch image {sc['image_url']}"
                if sc["image_url"].endswith(".svg"):
                    try:
                        root = ET.fromstring(img_res.text)
                        assert root.tag.endswith("svg")
                    except ET.ParseError as e:
                        raise AssertionError(f"Invalid SVG at {sc['image_url']}: {e}")

                # If OpenAI TTS audio URL is present, verify fetching binary content; otherwise verify Web Speech API mode
                if sc.get("audio_url"):
                    aud_res = client.get(sc["audio_url"])
                    assert aud_res.status_code == 200, f"Failed to fetch audio {sc['audio_url']}"
                    assert len(aud_res.content) > 100, f"Audio content too small at {sc['audio_url']}"
                else:
                    assert sc["audio_status"] == "completed", "Expected audio_status completed for Web Speech fallback"

            generated_stories.append(story)
        print(" -> All 4 Visual Engines and pedagogical profiles successfully generated and verified!")

        # 4. Interactive Quiz Verification
        print("\n[4] Testing Interactive Quiz Generation & Validation...")
        first_story = generated_stories[0]
        quiz_res = client.post(f"/api/story/{first_story['id']}/quiz")
        assert quiz_res.status_code == 200, f"Quiz generation failed: {quiz_res.text}"
        quiz = quiz_res.json()
        assert len(quiz["questions"]) == 4, f"Expected 4 questions, got {len(quiz['questions'])}"
        for idx, q in enumerate(quiz["questions"]):
            assert len(q["options"]) >= 2
            assert 0 <= q["correct_answer_index"] < len(q["options"])
            assert q["explanation"]
            print(f"    [PASS] Question {idx+1}: [{q['type']}] {q['question'][:55]}... (Answer index: {q['correct_answer_index']})")
        print(" -> Quiz engine verified successfully.")

        # 5. PDF Export Engine Verification
        print("\n[5] Testing PDF Export Generation...")
        pdf_res = client.get(f"/api/story/{first_story['id']}/pdf")
        assert pdf_res.status_code == 200, f"PDF export failed: {pdf_res.text}"
        assert pdf_res.headers["content-type"] == "application/pdf"
        assert len(pdf_res.content) > 3000, "PDF size suspiciously small"
        assert pdf_res.content.startswith(b"%PDF"), "Missing PDF magic byte header"
        print(f"    [PASS] PDF generated successfully (Size: {len(pdf_res.content)} bytes)")

        # 6. Scene Level Image and Audio Retries
        print("\n[6] Testing Scene Retry & Regeneration Endpoints...")
        retry_img = client.post(f"/api/story/{first_story['id']}/scene/1/image")
        assert retry_img.status_code == 200, f"Image retry failed: {retry_img.text}"
        assert retry_img.json()["image_status"] == "completed"
        print("    [PASS] Scene 1 image regenerated successfully.")

        retry_aud = client.post(f"/api/story/{first_story['id']}/scene/1/audio")
        assert retry_aud.status_code == 200, f"Audio retry failed: {retry_aud.text}"
        assert retry_aud.json()["audio_status"] == "completed"
        print("    [PASS] Scene 1 audio regenerated successfully.")

        # 7. Story History & Library Management
        print("\n[7] Testing Story Library & History Drawer Endpoints...")
        list_res = client.get("/api/stories")
        assert list_res.status_code == 200
        stories_list = list_res.json()
        assert len(stories_list) >= len(generated_stories)
        print(f"    [PASS] History drawer returned {len(stories_list)} stored stories.")

        # 8. Error Handling & Edge Cases
        print("\n[8] Testing Error Handling & Validation...")
        # Empty topic
        err_res = client.post("/api/generate-story", json={"topic": "   "})
        assert err_res.status_code == 422, f"Expected 422 for empty topic, got {err_res.status_code}"
        # Non-existent story
        err_404 = client.get("/api/story/nonexistent_xyz")
        assert err_404.status_code == 404, f"Expected 404, got {err_404.status_code}"
        print("    [PASS] Validation errors and 404 handlers verified.")

    print("\n" + "=" * 60)
    print("ALL LIVE SYSTEM VERIFICATIONS PASSED WITH 100% INTEGRITY!")
    print("=" * 60)

if __name__ == "__main__":
    run_live_verification()
