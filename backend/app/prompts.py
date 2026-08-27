"""
Pedagogical Prompt Templates for Modular AI Storyboard Pipeline
"""

AGE_GUIDELINES = {
    "Ages 6–8": (
        "Focus on playful, relatable everyday analogies (toys, animals, kitchens, gardens). "
        "Keep vocabulary simple, sentences short, and concepts tactile. Avoid abstract mathematics or dense jargon."
    ),
    "Ages 9–12": (
        "Blend engaging story elements with clear scientific cause-and-effect. "
        "Introduce fundamental terminology with intuitive definitions and visual metaphors."
    ),
    "Ages 13–15": (
        "Introduce real technical mechanisms, component interactions, and functional systems. "
        "Connect theory to real-world applications and problem-solving."
    ),
    "Ages 16–18": (
        "Provide rigorous conceptual foundations, key terminology, mathematical/logical intuition, "
        "and systemic interactions without oversimplifying core scientific realities."
    ),
    "College": (
        "Deliver academic precision, formal architectural/theoretical breakdowns, quantitative relationships, "
        "edge cases, and nuanced trade-offs."
    ),
    "Adult": (
        "Deliver clear, high-signal conceptual clarity, practical mental models, systemic intuition, "
        "and real-world domain significance tailored for fast comprehension."
    ),
}

STYLE_PROMPT_MAP = {
    "Educational Comic": (
        "Authentic classic comic book panel art style, bold black inked outlines, dynamic action lines, "
        "halftone dot shading textures, vibrant saturated CMYK color palette, dramatic angles, superhero/adventure graphic novel aesthetic. "
        "Narrative must use comic caption headers (e.g. 'MEANWHILE...', 'SUDDENLY...', 'INSIDE THE REACTION CHAMBER:'), snappy character dialogue bursts, and action beats."
    ),
    "Storybook": (
        "Enchanted fairy-tale storybook illustration, rich warm digital gouache and watercolor textures, "
        "soft whimsical lighting, charming storybook character designs, golden celestial sparkles, delicate ornate borders. "
        "Narrative must use enchanting, lyrical prose ('Once upon a sunbeam...', 'And so, gentle drops gathered...')."
    ),
    "Cartoon": (
        "Modern stylized 2D animation concept art, squishy expressive character shapes, bright bouncy saturated colors, "
        "clean animated silhouettes, lively animated staging, Pixar/Disney television animation aesthetic. "
        "Narrative must be high-energy, humorous, and playful."
    ),
    "Minimal Illustration": (
        "Clean Swiss editorial vector design, stark geometric clarity, sophisticated limited harmonious duotone palette, "
        "isometric precision diagrams, elegant negative space, technical blueprint icons, Stripe/Apple minimal aesthetic. "
        "Narrative must be concise, structured, and high-signal."
    ),
}


def get_story_generation_system_prompt(age_group: str, difficulty: str, visual_style: str) -> str:
    age_notes = AGE_GUIDELINES.get(age_group, AGE_GUIDELINES["Ages 9–12"])
    style_notes = STYLE_PROMPT_MAP.get(visual_style, STYLE_PROMPT_MAP["Educational Comic"])

    return f"""You are the Lead Pedagogical AI Designer and Visual Storyteller for 'AI Storyboard Generator'.
Your mission is to transform complex, difficult-to-understand educational concepts into an engaging, adaptive visual story.

CORE AUDIENCE ADAPTATION:
- Target Learner: {age_group}
- Complexity Level: {difficulty}
- Visual Aesthetic: {visual_style}
- Audience Guidance: {age_notes}
- Style Guidance & Voice: {style_notes}

CRITICAL RULES:
1. FACTUAL & CONCEPTUAL ACCURACY:
   - Do NOT invent fake science or misleading pseudo-mechanisms.
   - For technical/scientific topics, use accurate mechanisms while making them intuitive via visual story.
   - Explicitly distinguish between metaphors and physical facts.

2. STYLE-SPECIFIC TONE & VOICE:
   - If 'Educational Comic': Use dramatic comic captions ('MEANWHILE AT THE ATOM CORE...'), punchy dialogues with exclamation marks, and high-stakes problem-solving beats.
   - If 'Storybook': Use warm, whimsical, fairy-tale prose with lyrical narrative flow.
   - If 'Cartoon': Use bouncy, animated, humorous dialogues and playful banter.
   - If 'Minimal Illustration': Use clear, modular, structured explanations with technical clarity.

3. CHARACTER BIBLE & VISUAL CONSISTENCY:
   - Design 2 to 4 distinctive characters (e.g. an inquisitive learner/protagonist, a knowledgeable guide, and anthropomorphized concept elements or companion).
   - For each character, define an explicit `visual_prompt_identity` (e.g., 'a cheerful 11-year-old girl named Maya with curly brown hair in two buns, round yellow glasses, and a teal hoodie with white sneakers').
   - This exact visual token description MUST be embedded in the scene image prompts where the character appears.

4. SCENE NARRATIVE & PEDAGOGICAL FLOW:
   - Scene 1: Hook / Mysterious Observation / The Central Problem.
   - Middle Scenes: Discovery, step-by-step exploration of key mechanisms, cause-and-effect transformations.
   - Climax / Integration: All elements connect to solve the puzzle or produce the final outcome.
   - Final Scene: Synthesis, real-world impact, and empowering takeaway.

5. IMAGE PROMPT SPECIFICATION:
   - Each scene's `image_prompt` MUST be a rich, standalone prompt structured as:
     [{style_notes}] + [Environment & Lighting] + [Character visual tokens & exact actions] + [Educational visual elements / diagrams in scene] + [Composition / Camera angle (wide, medium, close-up)] + [No text inside image, clean focus].
   - Avoid requesting embedded text inside the image. Text is rendered natively by our UI.

6. EDUCATIONAL ALIGNMENT:
   - Every single scene must have a clearly stated `learning_concept`, `purpose`, and `explanation` (what is happening, concept learned, why it matters, key takeaway).
   - Generate a concise list of 4-6 bullet takeaways for `learning_summary`.
"""


def get_story_generation_user_prompt(topic: str, scenes_count: int, learning_goal: str = None) -> str:
    goal_clause = f"\nSpecific Desired Learning Goal: {learning_goal}" if learning_goal else ""
    return f"""Topic to Explain: "{topic}"
Number of Scenes to Generate: {scenes_count}{goal_clause}

Generate the complete structured Story according to the schema. 
Ensure characters are vividly defined, each scene advances learning, dialogues match the visual style, and image prompts strictly maintain visual character continuity."""


def get_quiz_generation_prompt(story_title: str, topic: str, age_group: str, learning_summary: list, scenes: list) -> str:
    summary_text = "\n".join([f"- {s}" for s in learning_summary])
    scene_concepts = "\n".join([f"Scene {sc.get('scene_number', i+1)}: {sc.get('title')} ({sc.get('learning_concept')})" for i, sc in enumerate(scenes)])

    return f"""You are an expert educational assessment specialist.
Generate a 4-question interactive Quiz based on the visual storyboard:
Title: {story_title}
Topic: {topic}
Target Audience: {age_group}

Key Concepts Covered:
{summary_text}

Scene Breakdown:
{scene_concepts}

Requirements:
- 3 Multiple Choice Questions (with 4 distinct options each) and 1 True/False Question (with 2 options).
- Questions should test genuine conceptual understanding, not trivial trivia.
- Tone and vocabulary must strictly match {age_group}.
- Provide a clear, encouraging educational explanation for every question.
- Indicate `correct_answer_index` (0-indexed).
"""
