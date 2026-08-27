import uuid
import datetime
import html
import re
from typing import List, Dict, Any, Tuple
from pathlib import Path
from app.models import (
    Story, LearnerProfile, LearningObjective, Character,
    DialogueLine, SceneExplanation, Scene, GenerationStatus,
    Quiz, QuizQuestion
)


def esc(text: Any) -> str:
    """Escapes special XML characters to guarantee 100% valid SVG markup."""
    if text is None:
        return ""
    return html.escape(str(text), quote=True)


def get_topic_category(topic: str) -> str:
    """Categorizes the topic into specialized pedagogical diagram domains."""
    t = topic.lower()
    if any(k in t for k in ["sort", "quicksort", "mergesort", "array", "binary search", "search", "tree", "graph", "recursion", "complexity", "o(n)", "algorithm", "data structure"]):
        return "algorithms"
    elif any(k in t for k in ["photo", "plant", "leaf", "chloroplast", "botany", "cell", "mitochondria", "biology", "dna", "gene", "crispr", "respiration"]):
        return "biology"
    elif any(k in t for k in ["ai", "neural", "machine learning", "deep learning", "computer", "data", "software", "network", "code", "transformer", "llm", "backprop"]):
        return "ai_tech"
    elif any(k in t for k in ["black hole", "space", "gravity", "astro", "star", "relativity", "quantum", "physics", "universe", "planet", "solar", "hawking"]):
        return "physics_space"
    elif any(k in t for k in ["battery", "electric", "circuit", "energy", "chemistry", "atom", "molecule", "current", "voltage", "power", "redox"]):
        return "energy_chemistry"
    return "general_science"


# ==============================================================================
# 🎯 PEDAGOGICAL TOPIC DIAGRAM ENGINE (W3Schools, VisuAlgo, Science Standards)
# ==============================================================================
def build_pedagogical_diagram(
    topic: str,
    concept: str,
    scene_number: int,
    total_scenes: int,
    visual_style: str
) -> Tuple[str, str]:
    """
    Generates authentic, crystal-clear, step-by-step educational SVG diagrams.
    Returns (diagram_markup, keyframe_styles).
    """
    cat = get_topic_category(topic)
    style_norm = visual_style.lower()
    is_comic = "comic" in style_norm
    is_storybook = "storybook" in style_norm
    is_cartoon = "cartoon" in style_norm
    is_minimal = "minimal" in style_norm

    stroke_color = "#000000" if is_comic else "#D4AF37" if is_storybook else "#0F172A" if is_cartoon else "#00F0FF"
    concept_safe = esc(concept)

    # --------------------------------------------------------------------------
    # DOMAIN 0: ALGORITHMS & DATA STRUCTURES (e.g. QuickSort, Binary Search)
    # --------------------------------------------------------------------------
    if cat == "algorithms":
        if scene_number == 1:
            # W3Schools Step 1: Unsorted Array & Pivot Selection
            styles = """
              @keyframes pointer-bob {
                0%, 100% { transform: translateY(0); }
                50% { transform: translateY(-8px); }
              }
              @keyframes pivot-pulse {
                0%, 100% { transform: scale(1); filter: drop-shadow(0 0 6px #F59E0B); }
                50% { transform: scale(1.08); filter: drop-shadow(0 0 16px #FBBF24); }
              }
              .ptr-anim { animation: pointer-bob 1.4s ease-in-out infinite; }
              .pivot-anim { transform-origin: 209px -5px; animation: pivot-pulse 1.8s ease-in-out infinite; }
            """
            markup = f"""
            <g transform="translate(400, 215)">
              <rect x="-260" y="-85" width="520" height="170" rx="10" fill="#0B1120" stroke="{stroke_color}" stroke-width="2"/>
              <text x="0" y="-95" font-family="monospace" font-size="11" font-weight="bold" fill="#38BDF8" text-anchor="middle">STEP 1: UNSORTED ARRAY // CHOOSE PIVOT ELEMENT</text>

              <!-- Array Boxes [8, 7, 2, 1, 0, 9, 6] -->
              <g stroke="{stroke_color}" stroke-width="2">
                <rect x="-240" y="-35" width="54" height="60" rx="6" fill="#1E293B"/><text x="-213" y="2" font-family="monospace" font-size="18" font-weight="bold" fill="#FFF" text-anchor="middle">8</text><text x="-213" y="42" font-family="monospace" font-size="9" fill="#94A3B8" text-anchor="middle">idx[0]</text>
                <rect x="-180" y="-35" width="54" height="60" rx="6" fill="#1E293B"/><text x="-153" y="2" font-family="monospace" font-size="18" font-weight="bold" fill="#FFF" text-anchor="middle">7</text><text x="-153" y="42" font-family="monospace" font-size="9" fill="#94A3B8" text-anchor="middle">idx[1]</text>
                <rect x="-120" y="-35" width="54" height="60" rx="6" fill="#1E293B"/><text x="-93" y="2" font-family="monospace" font-size="18" font-weight="bold" fill="#FFF" text-anchor="middle">2</text><text x="-93" y="42" font-family="monospace" font-size="9" fill="#94A3B8" text-anchor="middle">idx[2]</text>
                <rect x="-60" y="-35" width="54" height="60" rx="6" fill="#1E293B"/><text x="-33" y="2" font-family="monospace" font-size="18" font-weight="bold" fill="#FFF" text-anchor="middle">1</text><text x="-33" y="42" font-family="monospace" font-size="9" fill="#94A3B8" text-anchor="middle">idx[3]</text>
                <rect x="0" y="-35" width="54" height="60" rx="6" fill="#1E293B"/><text x="27" y="2" font-family="monospace" font-size="18" font-weight="bold" fill="#FFF" text-anchor="middle">0</text><text x="27" y="42" font-family="monospace" font-size="9" fill="#94A3B8" text-anchor="middle">idx[4]</text>
                <rect x="60" y="-35" width="54" height="60" rx="6" fill="#1E293B"/><text x="87" y="2" font-family="monospace" font-size="18" font-weight="bold" fill="#FFF" text-anchor="middle">9</text><text x="87" y="42" font-family="monospace" font-size="9" fill="#94A3B8" text-anchor="middle">idx[5]</text>
                
                <!-- Pivot Box (6) -->
                <g class="pivot-anim">
                  <rect x="180" y="-35" width="58" height="60" rx="8" fill="#F59E0B" stroke="#FFF" stroke-width="2.5"/>
                  <text x="209" y="3" font-family="monospace" font-size="22" font-weight="900" fill="#000" text-anchor="middle">6</text>
                  <text x="209" y="42" font-family="monospace" font-size="10" font-weight="bold" fill="#F59E0B" text-anchor="middle">PIVOT</text>
                </g>
              </g>

              <!-- Pointer Arrows -->
              <g transform="translate(-213, -48)" class="ptr-anim" fill="#38BDF8">
                <polygon points="0,0 -7,-12 7,-12"/>
                <text x="0" y="-16" font-family="monospace" font-size="10" font-weight="bold" fill="#38BDF8" text-anchor="middle">Scanner j</text>
              </g>

              <!-- Comparison Badge -->
              <rect x="-170" y="55" width="340" height="22" rx="4" fill="rgba(0,0,0,0.85)" stroke="#38BDF8" stroke-width="1"/>
              <text x="0" y="70" font-family="monospace" font-size="10" font-weight="bold" fill="#38BDF8" text-anchor="middle">COMPARE: Is element &lt;= 6? (Left &lt;= 6, Right &gt; 6)</text>
            </g>
            """
            return markup, styles

        elif scene_number == 2:
            # W3Schools Step 2: Linear Partitioning Pass & Swapping
            styles = """
              @keyframes swap-arc {
                0%, 100% { stroke-dashoffset: 0; opacity: 0.8; }
                50% { stroke-dashoffset: 20; opacity: 1; stroke: #F43F5E; }
              }
              .swap-path { stroke-dasharray: 6 4; animation: swap-arc 1.5s linear infinite; }
            """
            markup = f"""
            <g transform="translate(400, 215)">
              <rect x="-260" y="-85" width="520" height="170" rx="10" fill="#0B1120" stroke="{stroke_color}" stroke-width="2"/>
              <text x="0" y="-95" font-family="monospace" font-size="11" font-weight="bold" fill="#10B981" text-anchor="middle">STEP 2: TWO-WAY PARTITIONING // SWAP &amp; REORDER</text>

              <!-- Left Subarray Region (<= 6) -->
              <rect x="-245" y="-45" width="180" height="85" rx="8" fill="rgba(16, 185, 129, 0.15)" stroke="#10B981" stroke-width="2" stroke-dasharray="4 4"/>
              <text x="-155" y="-55" font-family="monospace" font-size="10" font-weight="bold" fill="#10B981" text-anchor="middle">LEFT SUBARRAY (≤ 6)</text>
              <g transform="translate(-235, -25)" stroke="{stroke_color}" stroke-width="2">
                <rect width="48" height="50" rx="6" fill="#10B981"/><text x="24" y="32" font-family="monospace" font-size="18" font-weight="bold" fill="#000" text-anchor="middle">2</text>
                <rect x="56" width="48" height="50" rx="6" fill="#10B981"/><text x="80" y="32" font-family="monospace" font-size="18" font-weight="bold" fill="#000" text-anchor="middle">1</text>
                <rect x="112" width="48" height="50" rx="6" fill="#10B981"/><text x="136" y="32" font-family="monospace" font-size="18" font-weight="bold" fill="#000" text-anchor="middle">0</text>
              </g>

              <!-- Locked Pivot (6) -->
              <g transform="translate(-40, -25)" stroke="#FFF" stroke-width="2.5">
                <rect width="56" height="52" rx="8" fill="#F59E0B"/>
                <text x="28" y="34" font-family="monospace" font-size="20" font-weight="900" fill="#000" text-anchor="middle">6</text>
                <text x="28" y="68" font-family="monospace" font-size="9" font-weight="bold" fill="#F59E0B" text-anchor="middle">PIVOT</text>
              </g>

              <!-- Right Subarray Region (> 6) -->
              <rect x="35" y="-45" width="210" height="85" rx="8" fill="rgba(244, 63, 94, 0.15)" stroke="#F43F5E" stroke-width="2" stroke-dasharray="4 4"/>
              <text x="140" y="-55" font-family="monospace" font-size="10" font-weight="bold" fill="#F43F5E" text-anchor="middle">RIGHT SUBARRAY (&gt; 6)</text>
              <g transform="translate(48, -25)" stroke="{stroke_color}" stroke-width="2">
                <rect width="48" height="50" rx="6" fill="#F43F5E"/><text x="24" y="32" font-family="monospace" font-size="18" font-weight="bold" fill="#FFF" text-anchor="middle">8</text>
                <rect x="56" width="48" height="50" rx="6" fill="#F43F5E"/><text x="80" y="32" font-family="monospace" font-size="18" font-weight="bold" fill="#FFF" text-anchor="middle">7</text>
                <rect x="112" width="48" height="50" rx="6" fill="#F43F5E"/><text x="136" y="32" font-family="monospace" font-size="18" font-weight="bold" fill="#FFF" text-anchor="middle">9</text>
              </g>

              <!-- Swap Curving Indicator -->
              <path d="M -150 -50 Q -40 -85 140 -50" fill="none" stroke="#FBBF24" stroke-width="2.5" class="swap-path"/>

              <rect x="-160" y="55" width="320" height="22" rx="4" fill="rgba(0,0,0,0.85)" stroke="#10B981" stroke-width="1"/>
              <text x="0" y="70" font-family="monospace" font-size="10" font-weight="bold" fill="#10B981" text-anchor="middle">LINEAR PARTITION PASS: O(n) TIME • IN-PLACE</text>
            </g>
            """
            return markup, styles

        elif scene_number == 3:
            # W3Schools Step 3: Pivot Fixed & Recursive Tree T(n) = 2T(n/2) + O(n)
            styles = """
              @keyframes tree-flow {
                0% { stroke-dashoffset: 24; }
                100% { stroke-dashoffset: 0; }
              }
              .tree-line { stroke-dasharray: 6 3; animation: tree-flow 1.2s linear infinite; }
            """
            markup = f"""
            <g transform="translate(400, 215)">
              <rect x="-260" y="-95" width="520" height="190" rx="10" fill="#0B1120" stroke="{stroke_color}" stroke-width="2"/>
              <text x="0" y="-105" font-family="monospace" font-size="11" font-weight="bold" fill="#38BDF8" text-anchor="middle">STEP 3: RECURSIVE DIVIDE &amp; CONQUER TREE // T(n) = 2T(n/2) + O(n)</text>

              <!-- Level 0 Root [8, 7, 2, 1, 0, 9, 6] -->
              <g transform="translate(0, -65)" stroke="{stroke_color}" stroke-width="1.5">
                <rect x="-85" y="-16" width="170" height="32" rx="6" fill="#38BDF8"/>
                <text x="0" y="5" font-family="monospace" font-size="11" font-weight="900" fill="#000" text-anchor="middle">[ 8, 7, 2, 1, 0, 9, 6 ]</text>
              </g>

              <!-- Tree Branch Lines -->
              <path d="M -35 -49 L -130 -15" stroke="#10B981" stroke-width="2.5" fill="none" class="tree-line"/>
              <path d="M 35 -49 L 130 -15" stroke="#F43F5E" stroke-width="2.5" fill="none" class="tree-line"/>

              <!-- Level 1 Left Subarray [2, 1, 0] -->
              <g transform="translate(-130, -5)" stroke="{stroke_color}" stroke-width="1.5">
                <rect x="-55" y="-15" width="110" height="30" rx="6" fill="#10B981"/>
                <text x="0" y="5" font-family="monospace" font-size="11" font-weight="bold" fill="#000" text-anchor="middle">[ 2, 1, 0 ]</text>
              </g>

              <!-- Center Fixed Pivot (6) -->
              <g transform="translate(0, -5)" stroke="#FFF" stroke-width="2">
                <rect x="-24" y="-15" width="48" height="30" rx="6" fill="#F59E0B"/>
                <text x="0" y="5" font-family="monospace" font-size="12" font-weight="900" fill="#000" text-anchor="middle">[6] ✓</text>
              </g>

              <!-- Level 1 Right Subarray [8, 7, 9] -->
              <g transform="translate(130, -5)" stroke="{stroke_color}" stroke-width="1.5">
                <rect x="-55" y="-15" width="110" height="30" rx="6" fill="#F43F5E"/>
                <text x="0" y="5" font-family="monospace" font-size="11" font-weight="bold" fill="#FFF" text-anchor="middle">[ 8, 7, 9 ]</text>
              </g>

              <!-- Level 2 Base Cases -->
              <path d="M -130 15 L -175 40" stroke="#10B981" stroke-width="1.5" fill="none"/>
              <path d="M -130 15 L -85 40" stroke="#10B981" stroke-width="1.5" fill="none"/>
              <text x="-175" y="54" font-family="monospace" font-size="10" font-weight="bold" fill="#10B981" text-anchor="middle">[0, 1]</text>
              <text x="-85" y="54" font-family="monospace" font-size="10" font-weight="bold" fill="#10B981" text-anchor="middle">[2]</text>

              <path d="M 130 15 L 85 40" stroke="#F43F5E" stroke-width="1.5" fill="none"/>
              <path d="M 130 15 L 175 40" stroke="#F43F5E" stroke-width="1.5" fill="none"/>
              <text x="85" y="54" font-family="monospace" font-size="10" font-weight="bold" fill="#F43F5E" text-anchor="middle">[7]</text>
              <text x="175" y="54" font-family="monospace" font-size="10" font-weight="bold" fill="#F43F5E" text-anchor="middle">[8, 9]</text>

              <rect x="-150" y="70" width="300" height="20" rx="4" fill="rgba(0,0,0,0.85)" stroke="#38BDF8" stroke-width="1"/>
              <text x="0" y="84" font-family="monospace" font-size="10" font-weight="bold" fill="#FACC15" text-anchor="middle">TREE RECURSION DEPTH: log₂(n) LEVELS</text>
            </g>
            """
            return markup, styles

        else:
            # W3Schools Step 4: Fully Sorted Convergence & Complexity Bounds
            styles = """
              @keyframes check-glow {
                0%, 100% { stroke: #10B981; }
                50% { stroke: #38BDF8; stroke-width: 3.5; }
              }
              .sorted-box { animation: check-glow 2s ease-in-out infinite; }
            """
            markup = f"""
            <g transform="translate(400, 215)">
              <rect x="-260" y="-85" width="520" height="170" rx="10" fill="#0B1120" stroke="{stroke_color}" stroke-width="2"/>
              <text x="0" y="-95" font-family="monospace" font-size="11" font-weight="bold" fill="#10B981" text-anchor="middle">STEP 4: FULLY SORTED ARRAY // COMPLEXITY BOUNDS</text>

              <!-- Final Sorted Array Elements [0, 1, 2, 6, 7, 8, 9] -->
              <g stroke="{stroke_color}" stroke-width="2" class="sorted-box">
                <rect x="-220" y="-35" width="54" height="60" rx="6" fill="#10B981"/><text x="-193" y="2" font-family="monospace" font-size="20" font-weight="900" fill="#000" text-anchor="middle">0</text><text x="-193" y="42" font-family="monospace" font-size="9" fill="#064E3B" text-anchor="middle">idx[0]</text>
                <rect x="-160" y="-35" width="54" height="60" rx="6" fill="#10B981"/><text x="-133" y="2" font-family="monospace" font-size="20" font-weight="900" fill="#000" text-anchor="middle">1</text><text x="-133" y="42" font-family="monospace" font-size="9" fill="#064E3B" text-anchor="middle">idx[1]</text>
                <rect x="-100" y="-35" width="54" height="60" rx="6" fill="#10B981"/><text x="-73" y="2" font-family="monospace" font-size="20" font-weight="900" fill="#000" text-anchor="middle">2</text><text x="-73" y="42" font-family="monospace" font-size="9" fill="#064E3B" text-anchor="middle">idx[2]</text>
                <rect x="-40" y="-35" width="54" height="60" rx="6" fill="#F59E0B"/><text x="-13" y="2" font-family="monospace" font-size="20" font-weight="900" fill="#000" text-anchor="middle">6</text><text x="-13" y="42" font-family="monospace" font-size="9" fill="#78350F" text-anchor="middle">PIVOT</text>
                <rect x="20" y="-35" width="54" height="60" rx="6" fill="#10B981"/><text x="47" y="2" font-family="monospace" font-size="20" font-weight="900" fill="#000" text-anchor="middle">7</text><text x="47" y="42" font-family="monospace" font-size="9" fill="#064E3B" text-anchor="middle">idx[4]</text>
                <rect x="80" y="-35" width="54" height="60" rx="6" fill="#10B981"/><text x="107" y="2" font-family="monospace" font-size="20" font-weight="900" fill="#000" text-anchor="middle">8</text><text x="107" y="42" font-family="monospace" font-size="9" fill="#064E3B" text-anchor="middle">idx[5]</text>
                <rect x="140" y="-35" width="54" height="60" rx="6" fill="#10B981"/><text x="167" y="2" font-family="monospace" font-size="20" font-weight="900" fill="#000" text-anchor="middle">9</text><text x="167" y="42" font-family="monospace" font-size="9" fill="#064E3B" text-anchor="middle">idx[6]</text>
              </g>

              <!-- Complexity Benchmarks -->
              <rect x="-180" y="55" width="360" height="24" rx="12" fill="rgba(0,0,0,0.9)" stroke="#10B981" stroke-width="1.5"/>
              <text x="0" y="71" font-family="monospace" font-size="11" font-weight="bold" fill="#10B981" text-anchor="middle">AVG TIME: O(n log n) • AUX STACK: O(log n)</text>
            </g>
            """
            return markup, styles

    # --------------------------------------------------------------------------
    # DOMAIN 1: BIOLOGY & PHOTOSYNTHESIS
    # --------------------------------------------------------------------------
    elif cat == "biology":
        if scene_number == 1:
            # Solar Photon Flux striking Leaf Chloroplasts
            styles = """
              @keyframes photon-flux {
                0% { transform: translateY(-40px) translateX(-15px); opacity: 0; }
                50% { opacity: 1; }
                100% { transform: translateY(90px) translateX(30px); opacity: 0; }
              }
              .photon-1 { animation: photon-flux 1.6s ease-in infinite; }
              .photon-2 { animation: photon-flux 1.6s ease-in 0.5s infinite; }
              .photon-3 { animation: photon-flux 1.6s ease-in 1.0s infinite; }
            """
            markup = f"""
            <g transform="translate(400, 215)">
              <rect x="-260" y="-85" width="520" height="170" rx="10" fill="#062E1E" stroke="{stroke_color}" stroke-width="2"/>
              <text x="0" y="-95" font-family="sans-serif" font-size="11" font-weight="bold" fill="#4ADE80" text-anchor="middle">STEP 1: SOLAR PHOTON ABSORPTION // PALISADE MESOPHYLL</text>

              <!-- Cuticle & Epidermis Layer -->
              <rect x="-240" y="-60" width="480" height="18" rx="4" fill="#86EFAC" stroke="{stroke_color}" stroke-width="1.5"/>
              <text x="-220" y="-47" font-family="sans-serif" font-size="9" font-weight="bold" fill="#064E3B">UPPER CUTICLE</text>

              <!-- Chloroplast Cells -->
              <g stroke="{stroke_color}" stroke-width="2" fill="#22C55E">
                <rect x="-220" y="-30" width="70" height="75" rx="8"/><circle cx="-185" cy="-5" r="7" fill="#15803D"/><circle cx="-185" cy="20" r="7" fill="#15803D"/>
                <rect x="-135" y="-30" width="70" height="75" rx="8"/><circle cx="-100" cy="-5" r="7" fill="#15803D"/><circle cx="-100" cy="20" r="7" fill="#15803D"/>
                <rect x="-50" y="-30" width="70" height="75" rx="8"/><circle cx="-15" cy="-5" r="7" fill="#15803D"/><circle cx="-15" cy="20" r="7" fill="#15803D"/>
                <rect x="35" y="-30" width="70" height="75" rx="8"/><circle cx="70" cy="-5" r="7" fill="#15803D"/><circle cx="70" cy="20" r="7" fill="#15803D"/>
                <rect x="120" y="-30" width="70" height="75" rx="8"/><circle cx="155" cy="-5" r="7" fill="#15803D"/><circle cx="155" cy="20" r="7" fill="#15803D"/>
              </g>

              <!-- Influx Photons -->
              <g fill="#FACC15" stroke="#000" stroke-width="1.5">
                <g class="photon-1" transform="translate(-150, -80)"><circle r="7"/><text y="3" font-size="7" font-weight="bold" fill="#000" text-anchor="middle">hν</text></g>
                <g class="photon-2" transform="translate(-30, -80)"><circle r="7"/><text y="3" font-size="7" font-weight="bold" fill="#000" text-anchor="middle">hν</text></g>
                <g class="photon-3" transform="translate(90, -80)"><circle r="7"/><text y="3" font-size="7" font-weight="bold" fill="#000" text-anchor="middle">hν</text></g>
              </g>

              <rect x="-140" y="55" width="280" height="22" rx="11" fill="rgba(0,0,0,0.85)" stroke="#FACC15" stroke-width="1.5"/>
              <text x="0" y="70" font-family="monospace" font-size="10" font-weight="bold" fill="#FACC15" text-anchor="middle">SUNLIGHT PHOTON FLUX (λ = 680nm)</text>
            </g>
            """
            return markup, styles

        elif scene_number == 2:
            # Photolysis Water Splitting Reaction (2H2O -> 4H+ + 4e- + O2)
            styles = """
              @keyframes oxygen-bubble {
                0% { transform: translateY(0); opacity: 0; }
                50% { opacity: 1; }
                100% { transform: translateY(-70px); opacity: 0; }
              }
              .o2-bubble-1 { animation: oxygen-bubble 2s ease-out infinite; }
              .o2-bubble-2 { animation: oxygen-bubble 2s ease-out 0.8s infinite; }
            """
            markup = f"""
            <g transform="translate(400, 215)">
              <rect x="-260" y="-85" width="520" height="170" rx="10" fill="#062E1E" stroke="{stroke_color}" stroke-width="2"/>
              <text x="0" y="-95" font-family="sans-serif" font-size="11" font-weight="bold" fill="#38BDF8" text-anchor="middle">STEP 2: PHOTOLYSIS // 2H₂O → 4H⁺ + 4e⁻ + O₂ ↑</text>

              <!-- Water Molecule H2O -->
              <g transform="translate(-130, 0)" stroke="{stroke_color}" stroke-width="2">
                <circle cx="0" cy="0" r="30" fill="#0284C7"/>
                <text x="0" y="6" font-family="sans-serif" font-size="14" font-weight="bold" fill="#FFF" text-anchor="middle">2 H₂O</text>
              </g>

              <!-- Splitting Arrow -->
              <path d="M -85 0 L -35 0" stroke="#FACC15" stroke-width="4"/>
              <polygon points="-35,0 -48,-8 -48,8" fill="#FACC15"/>

              <!-- Dissociated Ions and Electrons -->
              <g transform="translate(30, -25)" stroke="{stroke_color}" stroke-width="1.5">
                <circle cx="0" cy="0" r="18" fill="#F59E0B"/><text x="0" y="4" font-size="10" font-weight="bold" fill="#000" text-anchor="middle">4 H⁺</text>
                <circle cx="60" cy="0" r="18" fill="#FACC15"/><text x="60" y="4" font-size="10" font-weight="bold" fill="#000" text-anchor="middle">4 e⁻</text>
              </g>

              <!-- Rising O2 Gas Bubble -->
              <g class="o2-bubble-1" transform="translate(140, 10)">
                <circle cx="0" cy="0" r="22" fill="#F43F5E" stroke="#FFF" stroke-width="2"/>
                <text x="0" y="5" font-family="sans-serif" font-size="12" font-weight="bold" fill="#FFF" text-anchor="middle">O₂ ↑</text>
              </g>

              <rect x="-160" y="55" width="320" height="22" rx="4" fill="rgba(0,0,0,0.85)" stroke="#38BDF8" stroke-width="1"/>
              <text x="0" y="70" font-family="monospace" font-size="10" font-weight="bold" fill="#38BDF8" text-anchor="middle">LIGHT REACTION: OXYGEN LIBERATION</text>
            </g>
            """
            return markup, styles

        elif scene_number == 3:
            # Electron Transport Chain & ATP Synthase
            styles = """
              @keyframes rotor-spin {
                0% { transform: rotate(0deg); }
                100% { transform: rotate(360deg); }
              }
              .atp-rotor { transform-origin: 130px 0px; animation: rotor-spin 4s linear infinite; }
            """
            markup = f"""
            <g transform="translate(400, 215)">
              <rect x="-260" y="-85" width="520" height="170" rx="10" fill="#062E1E" stroke="{stroke_color}" stroke-width="2"/>
              <text x="0" y="-95" font-family="sans-serif" font-size="11" font-weight="bold" fill="#FACC15" text-anchor="middle">STEP 3: ELECTRON TRANSPORT &amp; ATP SYNTHASE</text>

              <!-- Thylakoid Membrane Bilayer -->
              <rect x="-240" y="-12" width="480" height="24" rx="4" fill="#15803D" stroke="{stroke_color}" stroke-width="1.5"/>
              <text x="-210" y="4" font-family="monospace" font-size="9" font-weight="bold" fill="#86EFAC">THYLAKOID MEMBRANE</text>

              <!-- PS II -->
              <rect x="-140" y="-35" width="55" height="70" rx="8" fill="#16A34A" stroke="{stroke_color}" stroke-width="2"/>
              <text x="-112" y="5" font-family="sans-serif" font-size="10" font-weight="bold" fill="#FFF" text-anchor="middle">PS II</text>

              <!-- Cytochrome -->
              <rect x="-40" y="-35" width="55" height="70" rx="8" fill="#0D9488" stroke="{stroke_color}" stroke-width="2"/>
              <text x="-12" y="5" font-family="sans-serif" font-size="10" font-weight="bold" fill="#FFF" text-anchor="middle">Cyt b6f</text>

              <!-- ATP Synthase Turbine -->
              <g class="atp-rotor">
                <circle cx="130" cy="0" r="32" fill="#D97706" stroke="{stroke_color}" stroke-width="2"/>
                <line x1="100" y1="0" x2="160" y2="0" stroke="#FFF" stroke-width="3"/>
                <line x1="130" y1="-30" x2="130" y2="30" stroke="#FFF" stroke-width="3"/>
              </g>
              <text x="130" y="48" font-family="sans-serif" font-size="10" font-weight="bold" fill="#FEF08A" text-anchor="middle">ATP SYNTHASE</text>

              <rect x="-150" y="55" width="300" height="22" rx="4" fill="rgba(0,0,0,0.85)" stroke="#FACC15" stroke-width="1"/>
              <text x="0" y="70" font-family="monospace" font-size="10" font-weight="bold" fill="#FACC15" text-anchor="middle">ADP + Pi → ATP • NADP⁺ → NADPH</text>
            </g>
            """
            return markup, styles

        else:
            # Calvin Cycle & Glucose Sugar Synthesis
            styles = """
              @keyframes wheel-spin {
                0% { transform: rotate(0deg); }
                100% { transform: rotate(360deg); }
              }
              .calvin-wheel { transform-origin: 0px 0px; animation: wheel-spin 8s linear infinite; }
            """
            markup = f"""
            <g transform="translate(400, 215)">
              <rect x="-260" y="-85" width="520" height="170" rx="10" fill="#062E1E" stroke="{stroke_color}" stroke-width="2"/>
              <text x="0" y="-95" font-family="sans-serif" font-size="11" font-weight="bold" fill="#4ADE80" text-anchor="middle">STEP 4: CALVIN CYCLE // GLUCOSE SUGAR (C₆H₁₂O₆)</text>

              <!-- Central Calvin Cycle Wheel -->
              <g class="calvin-wheel">
                <circle cx="0" cy="0" r="50" fill="none" stroke="#22C55E" stroke-width="6" stroke-dasharray="16 8"/>
                <polygon points="0,-50 10,-38 -10,-38" fill="#22C55E"/>
                <polygon points="50,0 38,10 38,-10" fill="#22C55E"/>
                <polygon points="0,50 -10,38 10,38" fill="#22C55E"/>
                <polygon points="-50,0 -38,-10 -38,10" fill="#22C55E"/>
              </g>

              <!-- Hexagonal Glucose Molecule Ring -->
              <g transform="translate(0, 0)" stroke="{stroke_color}" stroke-width="2">
                <polygon points="0,-25 22,-12 22,12 0,25 -22,12 -22,-12" fill="#F59E0B"/>
                <text x="0" y="5" font-family="sans-serif" font-size="10" font-weight="bold" fill="#000" text-anchor="middle">C₆H₁₂O₆</text>
              </g>

              <!-- Influx CO2 -->
              <g transform="translate(-140, 0)">
                <rect x="-40" y="-18" width="80" height="36" rx="6" fill="#38BDF8" stroke="{stroke_color}" stroke-width="2"/>
                <text x="0" y="5" font-family="sans-serif" font-size="12" font-weight="bold" fill="#000" text-anchor="middle">+ 6 CO₂</text>
              </g>

              <!-- Outflux Sugar -->
              <g transform="translate(140, 0)">
                <rect x="-50" y="-18" width="100" height="36" rx="6" fill="#10B981" stroke="{stroke_color}" stroke-width="2"/>
                <text x="0" y="5" font-family="sans-serif" font-size="12" font-weight="bold" fill="#000" text-anchor="middle">GLUCOSE</text>
              </g>

              <rect x="-160" y="55" width="320" height="22" rx="4" fill="rgba(0,0,0,0.85)" stroke="#10B981" stroke-width="1"/>
              <text x="0" y="70" font-family="monospace" font-size="10" font-weight="bold" fill="#10B981" text-anchor="middle">STROMA MATRIX: LIGHT-INDEPENDENT FIXATION</text>
            </g>
            """
            return markup, styles

    # --------------------------------------------------------------------------
    # DOMAIN 2: AI & NEURAL NETWORKS
    # --------------------------------------------------------------------------
    elif cat == "ai_tech":
        styles = """
          @keyframes synapse-flow {
            0% { stroke-dashoffset: 32; }
            100% { stroke-dashoffset: 0; }
          }
          .synapse-bus { stroke-dasharray: 6 3; animation: synapse-flow 1.2s linear infinite; }
        """
        markup = f"""
        <g transform="translate(400, 215)">
          <rect x="-260" y="-85" width="520" height="170" rx="10" fill="#090D16" stroke="{stroke_color}" stroke-width="2"/>
          <text x="0" y="-95" font-family="monospace" font-size="11" font-weight="bold" fill="#38BDF8" text-anchor="middle">NEURAL ARCHITECTURE // LAYERED PROPAGATION (STEP {scene_number})</text>

          <!-- Input Layer X -->
          <g transform="translate(-160, 0)" stroke="{stroke_color}" stroke-width="1.5">
            <circle cx="0" cy="-40" r="14" fill="#10B981"/><text x="0" y="-36" font-size="9" font-weight="bold" fill="#000" text-anchor="middle">x₁</text>
            <circle cx="0" cy="0" r="14" fill="#10B981"/><text x="0" y="4" font-size="9" font-weight="bold" fill="#000" text-anchor="middle">x₂</text>
            <circle cx="0" cy="40" r="14" fill="#10B981"/><text x="0" y="44" font-size="9" font-weight="bold" fill="#000" text-anchor="middle">x₃</text>
          </g>

          <!-- Synaptic Lines -->
          <g stroke="#38BDF8" stroke-width="1.5" class="synapse-bus">
            <line x1="-146" y1="-40" x2="-55" y2="-30"/>
            <line x1="-146" y1="0" x2="-55" y2="0"/>
            <line x1="-146" y1="40" x2="-55" y2="30"/>
            <line x1="-25" y1="-30" x2="55" y2="-20"/>
            <line x1="-25" y1="30" x2="55" y2="20"/>
            <line x1="85" y1="-20" x2="146" y2="0"/>
            <line x1="85" y1="20" x2="146" y2="0"/>
          </g>

          <!-- Hidden Layer 1 -->
          <g transform="translate(-40, 0)" stroke="{stroke_color}" stroke-width="1.5">
            <circle cx="0" cy="-30" r="15" fill="#6366F1"/>
            <circle cx="0" cy="30" r="15" fill="#6366F1"/>
          </g>

          <!-- Hidden Layer 2 -->
          <g transform="translate(70, 0)" stroke="{stroke_color}" stroke-width="1.5">
            <circle cx="0" cy="-20" r="15" fill="#A855F7"/>
            <circle cx="0" cy="20" r="15" fill="#A855F7"/>
          </g>

          <!-- Output Node y -->
          <g transform="translate(160, 0)" stroke="{stroke_color}" stroke-width="1.5">
            <circle cx="0" cy="0" r="18" fill="#F43F5E"/><text x="0" y="4" font-size="10" font-weight="bold" fill="#FFF" text-anchor="middle">ŷ</text>
          </g>

          <rect x="-160" y="55" width="320" height="22" rx="4" fill="rgba(0,0,0,0.85)" stroke="#38BDF8" stroke-width="1"/>
          <text x="0" y="70" font-family="monospace" font-size="10" font-weight="bold" fill="#38BDF8" text-anchor="middle">FORWARD: ŷ = σ(W₂ · ReLU(W₁ · x + b₁))</text>
        </g>
        """
        return markup, styles

    # --------------------------------------------------------------------------
    # DOMAIN 3: UNIVERSAL SCIENCE & GENERAL DOMAINS
    # --------------------------------------------------------------------------
    else:
        styles = """
          @keyframes core-pulse {
            0%, 100% { transform: scale(1); }
            50% { transform: scale(1.08); }
          }
          .core-node { animation: core-pulse 2s ease-in-out infinite; }
        """
        markup = f"""
        <g transform="translate(400, 215)">
          <rect x="-260" y="-85" width="520" height="170" rx="10" fill="#0B1120" stroke="{stroke_color}" stroke-width="2"/>
          <text x="0" y="-95" font-family="monospace" font-size="11" font-weight="bold" fill="#38BDF8" text-anchor="middle">SYSTEMIC FLOW SPECIFICATION // STEP 0{scene_number}</text>

          <g transform="translate(-160, 0)" stroke="{stroke_color}" stroke-width="2">
            <rect x="-45" y="-35" width="90" height="70" rx="6" fill="#1E293B"/>
            <text x="0" y="-5" font-family="sans-serif" font-size="11" font-weight="bold" fill="#10B981" text-anchor="middle">INPUT</text>
            <text x="0" y="18" font-family="sans-serif" font-size="9" fill="#94A3B8" text-anchor="middle">STATE 0{scene_number}</text>
          </g>

          <line x1="-115" y1="0" x2="-55" y2="0" stroke="#38BDF8" stroke-width="3" stroke-dasharray="6 3"/>

          <g transform="translate(0, 0)" class="core-node" stroke="{stroke_color}" stroke-width="2.5">
            <rect x="-50" y="-45" width="100" height="90" rx="10" fill="#312E81"/>
            <circle cx="0" cy="-8" r="18" fill="#F59E0B"/>
            <text x="0" y="-4" font-family="sans-serif" font-size="10" font-weight="900" fill="#000" text-anchor="middle">CORE</text>
            <text x="0" y="26" font-family="sans-serif" font-size="9" font-weight="bold" fill="#FACC15" text-anchor="middle">CATALYST</text>
          </g>

          <line x1="50" y1="0" x2="115" y2="0" stroke="#38BDF8" stroke-width="3" stroke-dasharray="6 3"/>

          <g transform="translate(160, 0)" stroke="{stroke_color}" stroke-width="2">
            <rect x="-45" y="-35" width="90" height="70" rx="6" fill="#1E293B"/>
            <text x="0" y="-5" font-family="sans-serif" font-size="11" font-weight="bold" fill="#F43F5E" text-anchor="middle">OUTPUT</text>
            <text x="0" y="18" font-family="sans-serif" font-size="9" fill="#94A3B8" text-anchor="middle">SYNTHESIS</text>
          </g>

          <rect x="-160" y="55" width="320" height="22" rx="4" fill="rgba(0,0,0,0.85)" stroke="#38BDF8" stroke-width="1"/>
          <text x="0" y="70" font-family="monospace" font-size="10" font-weight="bold" fill="#38BDF8" text-anchor="middle">PRINCIPLE: {esc(concept.upper())}</text>
        </g>
        """
        return markup, styles


# ==============================================================================
# 1. 💥 EDUCATIONAL COMIC RENDERING ENGINE (Authentic Graphic Novel Strip)
# ==============================================================================
def render_comic_svg(title: str, concept: str, scene_number: int, total_scenes: int, characters: List[str], topic: str) -> str:
    """Renders a real multi-panel comic book strip with characters, speech balloons, and the topic diagram embedded in the action."""
    char1 = esc(characters[0]) if characters else "HERO"
    char2 = esc(characters[1]) if len(characters) > 1 else "ASSISTANT"
    sfx_list = ["💥 POW!", "⚡ ZAP!", "🔬 ZOOM!", "✨ BAM!", "💡 EUREKA!", "🌪️ SWAP!"]
    sfx = sfx_list[(scene_number - 1) % len(sfx_list)]

    diagram_markup, diagram_styles = build_pedagogical_diagram(topic, concept, scene_number, total_scenes, "Educational Comic")

    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 800 500" width="100%" height="100%">
  <defs>
    <style>
      {diagram_styles}
      @keyframes comic-pop {{
        0%, 100% {{ transform: translate(660px, 120px) rotate(-6deg) scale(1); }}
        50% {{ transform: translate(660px, 118px) rotate(4deg) scale(1.08); }}
      }}
      .sfx-anim {{ animation: comic-pop 1.5s ease-in-out infinite; }}
    </style>
    <pattern id="halftone_{scene_number}" width="12" height="12" patternUnits="userSpaceOnUse" patternTransform="rotate(45)">
      <circle cx="6" cy="6" r="2.5" fill="#000000" opacity="0.12"/>
    </pattern>
    <filter id="comic_drop">
      <feDropShadow dx="5" dy="5" stdDeviation="0" flood-color="#000000"/>
    </filter>
  </defs>

  <!-- Heavy Comic Outer Page -->
  <rect width="800" height="500" fill="#000000"/>
  <rect x="10" y="10" width="780" height="480" fill="#FFFDE7"/>
  <rect x="10" y="10" width="780" height="480" fill="url(#halftone_{scene_number})"/>

  <!-- Top Comic Header Banner -->
  <g transform="translate(18, 18)" filter="url(#comic_drop)">
    <rect width="764" height="40" fill="#FFE600" stroke="#000000" stroke-width="3"/>
    <text x="20" y="26" font-family="Impact, Arial Black" font-size="17" font-weight="900" fill="#D50000" letter-spacing="1">PANEL #{scene_number} • {esc(topic.upper()[:28])}</text>
    <rect x="630" y="6" width="120" height="28" fill="#000000"/>
    <text x="690" y="25" font-family="Impact, Arial Black" font-size="13" font-weight="bold" fill="#00E5FF" text-anchor="middle">GRAPHIC COMIC</text>
  </g>

  <!-- Main Pedagogical Scientific Diagram in Center -->
  {diagram_markup}

  <!-- SFX Burst Sticker -->
  <g class="sfx-anim" filter="url(#comic_drop)">
    <polygon points="0,-25 12,-10 28,-18 20,4 36,16 12,16 8,32 -8,20 -24,28 -16,8 -36,0 -16,-12 -24,-28" fill="#FFE600" stroke="#000" stroke-width="3"/>
    <text x="0" y="6" font-family="Impact, Arial Black" font-size="14" font-weight="900" fill="#D50000" text-anchor="middle">{esc(sfx)}</text>
  </g>

  <!-- Character 1 Speech Balloon Left -->
  <g transform="translate(30, 360)" filter="url(#comic_drop)">
    <rect width="180" height="42" rx="8" fill="#FFFFFF" stroke="#000000" stroke-width="2.5"/>
    <text x="90" y="18" font-family="Impact, Arial Black" font-size="11" font-weight="bold" fill="#00838F" text-anchor="middle">{char1.upper()}:</text>
    <text x="90" y="34" font-family="Arial, sans-serif" font-size="11" font-weight="bold" fill="#000" text-anchor="middle">"Analyzing mechanism!"</text>
  </g>

  <!-- Bottom Yellow Comic Narration Box -->
  <g transform="translate(220, 360)" filter="url(#comic_drop)">
    <rect width="550" height="110" fill="#FFF59D" stroke="#000000" stroke-width="3"/>
    <text x="16" y="24" font-family="Impact, Arial Black" font-size="13" font-weight="900" fill="#D50000" letter-spacing="1">OBSERVATION:</text>
    <text x="120" y="24" font-family="Arial, sans-serif" font-size="12" font-weight="bold" fill="#000000">“{esc(title.upper())}”</text>
    <text x="16" y="50" font-family="Arial, sans-serif" font-size="12" font-weight="bold" fill="#1A237E">KEY PRINCIPLE: {esc(concept.upper())}</text>
  </g>

  <!-- Heavy Outer Border -->
  <rect x="6" y="6" width="788" height="488" fill="none" stroke="#000000" stroke-width="12"/>
</svg>"""


# ==============================================================================
# 2. 🎬 2D ANIMATED CARTOON EXPLAINER (TED-Ed / Kurzgesagt Style)
# ==============================================================================
def render_cartoon_svg(title: str, concept: str, scene_number: int, total_scenes: int, characters: List[str], topic: str) -> str:
    """Renders a modern animated vector explainer stage with animated character mascots and clear teaching visuals."""
    char1 = esc(characters[0]) if characters else "Mascot"
    diagram_markup, diagram_styles = build_pedagogical_diagram(topic, concept, scene_number, total_scenes, "Cartoon")

    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 800 500" width="100%" height="100%">
  <defs>
    <style>
      {diagram_styles}
      @keyframes mascot-sway {{
        0%, 100% {{ transform: translate(110px, 260px) rotate(-3deg) scale(1); }}
        50% {{ transform: translate(110px, 252px) rotate(3deg) scale(1.03); }}
      }}
      .cartoon-mascot {{ animation: mascot-sway 2.5s ease-in-out infinite; }}
    </style>
    <linearGradient id="cartoon_bg_{scene_number}" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#0F172A"/>
      <stop offset="100%" stop-color="#1E1B4B"/>
    </linearGradient>
    <filter id="cartoon_drop">
      <feDropShadow dx="0" dy="6" stdDeviation="3" flood-color="#000000" flood-opacity="0.3"/>
    </filter>
  </defs>

  <!-- Modern Animated Explainer Stage Background -->
  <rect width="800" height="500" rx="24" fill="url(#cartoon_bg_{scene_number})"/>

  <!-- Top Explainer Header Tags -->
  <g transform="translate(32, 24)" filter="url(#cartoon_drop)">
    <rect width="180" height="36" rx="18" fill="#FEF08A" stroke="#0F172A" stroke-width="2.5"/>
    <text x="90" y="23" font-family="Trebuchet MS, sans-serif" font-size="13" font-weight="900" fill="#0F172A" text-anchor="middle">★ STEP {scene_number} OF {total_scenes} ★</text>
  </g>
  <g transform="translate(580, 24)" filter="url(#cartoon_drop)">
    <rect width="188" height="36" rx="18" fill="#38BDF8" stroke="#0F172A" stroke-width="2.5"/>
    <text x="94" y="23" font-family="Trebuchet MS, sans-serif" font-size="12" font-weight="900" fill="#0F172A" text-anchor="middle">ANIMATED EXPLAINER</text>
  </g>

  <!-- Left Side: Animated Mascot with Pointer Wand -->
  <g class="cartoon-mascot" filter="url(#cartoon_drop)">
    <circle cx="0" cy="0" r="45" fill="#F43F5E" stroke="#0F172A" stroke-width="3.5"/>
    <ellipse cx="-12" cy="-8" rx="10" ry="14" fill="#FFF" stroke="#0F172A" stroke-width="2.5"/><circle cx="-9" cy="-6" r="5" fill="#0F172A"/>
    <ellipse cx="12" cy="-8" rx="10" ry="14" fill="#FFF" stroke="#0F172A" stroke-width="2.5"/><circle cx="15" cy="-6" r="5" fill="#0F172A"/>
    <path d="M -14 10 Q 0 24 14 10" fill="#FFF" stroke="#0F172A" stroke-width="3"/>
    <!-- Pointer Wand -->
    <line x1="28" y1="12" x2="80" y2="-15" stroke="#FDE047" stroke-width="4" stroke-linecap="round"/>
    <polygon points="80,-15 90,-10 86,-22" fill="#FACC15" stroke="#0F172A" stroke-width="2"/>
    <rect x="-35" y="52" width="70" height="20" rx="10" fill="#FFF" stroke="#0F172A" stroke-width="2"/>
    <text x="0" y="66" font-family="Trebuchet MS, sans-serif" font-size="10" font-weight="900" fill="#0F172A" text-anchor="middle">{char1}</text>
  </g>

  <!-- Center Stage: Real Pedagogical Topic Diagram -->
  <g transform="translate(60, 0)">
    {diagram_markup}
  </g>

  <!-- Bottom Explainer Card Banner -->
  <g transform="translate(40, 410)" filter="url(#cartoon_drop)">
    <rect width="720" height="66" rx="16" fill="#FFFFFF" stroke="#0F172A" stroke-width="3"/>
    <text x="360" y="28" font-family="Trebuchet MS, sans-serif" font-size="16" font-weight="900" fill="#0F172A" text-anchor="middle">★ {esc(title)} ★</text>
    <text x="360" y="50" font-family="Trebuchet MS, sans-serif" font-size="11" font-weight="bold" fill="#0284C7" text-anchor="middle">TOPIC: {esc(topic)}</text>
  </g>

  <!-- Outer Border -->
  <rect x="8" y="8" width="784" height="484" rx="20" fill="none" stroke="#0F172A" stroke-width="8"/>
</svg>"""


# ==============================================================================
# 3. 📖 ILLUMINATED STORYBOOK (Fairy Tale / Ancient Lore)
# ==============================================================================
def render_storybook_svg(title: str, concept: str, scene_number: int, total_scenes: int, characters: List[str], topic: str) -> str:
    """Renders an illuminated fairy-tale manuscript with parchment scroll, gold filigree, and authentic science diagrams."""
    diagram_markup, diagram_styles = build_pedagogical_diagram(topic, concept, scene_number, total_scenes, "Storybook")

    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 800 500" width="100%" height="100%">
  <defs>
    <style>
      {diagram_styles}
      @keyframes twinkle {{
        0%, 100% {{ opacity: 0.3; }}
        50% {{ opacity: 1; }}
      }}
      .star-twinkle {{ animation: twinkle 2s ease-in-out infinite; }}
    </style>
    <radialGradient id="story_grad_{scene_number}" cx="50%" cy="35%" r="75%">
      <stop offset="0%" stop-color="#2D1D40"/>
      <stop offset="50%" stop-color="#1A1129"/>
      <stop offset="100%" stop-color="#0C0717"/>
    </radialGradient>
    <linearGradient id="gold_leaf" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#FFF3B0"/>
      <stop offset="50%" stop-color="#D4AF37"/>
      <stop offset="100%" stop-color="#AA771C"/>
    </linearGradient>
    <filter id="gold_glow">
      <feGaussianBlur stdDeviation="3" result="blur"/>
      <feMerge><feMergeNode in="blur"/><feMergeNode in="SourceGraphic"/></feMerge>
    </filter>
  </defs>

  <!-- Deep Royal Velvet Base -->
  <rect width="800" height="500" fill="#0C0717"/>
  <rect x="16" y="16" width="768" height="468" rx="18" fill="url(#story_grad_{scene_number})"/>

  <!-- Celestial Stars -->
  <g class="star-twinkle" fill="#FFEAA7">
    <circle cx="100" cy="60" r="2.5"/><circle cx="700" cy="70" r="3"/><circle cx="250" cy="100" r="2"/><circle cx="550" cy="90" r="2.5"/>
  </g>

  <!-- Top Storybook Chapter Header -->
  <g transform="translate(400, 48)">
    <path d="M -180 -14 L 180 -14 L 160 14 L -160 14 Z" fill="url(#gold_leaf)" filter="url(#gold_glow)"/>
    <text x="0" y="5" font-family="Georgia, serif" font-size="13" font-weight="bold" font-style="italic" fill="#2A1B0E" text-anchor="middle" letter-spacing="2">CHAPTER {scene_number} • {esc(topic.upper()[:22])}</text>
  </g>

  <!-- Real Pedagogical Scientific Diagram in Center -->
  {diagram_markup}

  <!-- Title Parchment Scroll -->
  <g transform="translate(400, 395)">
    <rect x="-240" y="-18" width="480" height="36" rx="18" fill="rgba(255, 253, 240, 0.95)" stroke="url(#gold_leaf)" stroke-width="2.5"/>
    <text x="0" y="5" font-family="Georgia, serif" font-size="14" font-weight="bold" fill="#3D2817" text-anchor="middle">“{esc(title)}”</text>
  </g>

  <!-- Ornate Golden Outer Frame -->
  <rect x="16" y="16" width="768" height="468" rx="18" fill="none" stroke="url(#gold_leaf)" stroke-width="3"/>
</svg>"""


# ==============================================================================
# 4. 📐 MINIMAL ILLUSTRATION (Engineering Blueprint / Technical Schematic)
# ==============================================================================
def render_minimal_svg(title: str, concept: str, scene_number: int, total_scenes: int, characters: List[str], topic: str) -> str:
    """Renders high-precision CAD engineering blueprint with formal mathematical notation and real system diagrams."""
    diagram_markup, diagram_styles = build_pedagogical_diagram(topic, concept, scene_number, total_scenes, "Minimal Illustration")

    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 800 500" width="100%" height="100%">
  <defs>
    <style>
      {diagram_styles}
    </style>
  </defs>

  <!-- Clean Obsidian Blueprint Base -->
  <rect width="800" height="500" fill="#090D16"/>

  <!-- Precision Technical Blueprint Grid -->
  <g stroke="rgba(255,255,255,0.06)" stroke-width="1">
    <line x1="80" y1="0" x2="80" y2="500"/><line x1="240" y1="0" x2="240" y2="500"/>
    <line x1="400" y1="0" x2="400" y2="500"/><line x1="560" y1="0" x2="560" y2="500"/><line x1="720" y1="0" x2="720" y2="500"/>
    <line x1="0" y1="100" x2="800" y2="100"/><line x1="0" y1="250" x2="800" y2="250"/><line x1="0" y1="400" x2="800" y2="400"/>
  </g>

  <!-- Top Metadata Monospace Bar -->
  <g transform="translate(48, 48)">
    <text font-family="monospace" font-size="11" font-weight="700" fill="#00F0FF" letter-spacing="2">[SYS.SPEC // MOD.0{scene_number} / 0{total_scenes}]</text>
  </g>
  <g transform="translate(560, 48)">
    <text font-family="monospace" font-size="11" font-weight="700" fill="rgba(255,255,255,0.4)" letter-spacing="1">STATE.MACHINE // CAD-V2</text>
  </g>

  <!-- Real Pedagogical Scientific Diagram in Center -->
  {diagram_markup}

  <!-- Technical Spec Headline -->
  <g transform="translate(400, 395)">
    <text font-family="Inter, -apple-system, monospace" font-size="15" font-weight="800" fill="#FFFFFF" text-anchor="middle" letter-spacing="-0.5">{esc(title)}</text>
  </g>

  <!-- Hairline Outer Border -->
  <rect x="8" y="8" width="784" height="484" fill="none" stroke="rgba(255,255,255,0.1)" stroke-width="1"/>
</svg>"""


def generate_scene_svg(
    title: str,
    concept: str,
    scene_number: int,
    total_scenes: int,
    characters: List[str],
    visual_style: str = "Educational Comic",
    output_path: Path = None,
    topic: str = "Science"
) -> str:
    """Dispatches artwork generation to the dedicated engine for the user's selected visual style."""
    style_normalized = visual_style.lower()

    if "comic" in style_normalized:
        svg = render_comic_svg(title, concept, scene_number, total_scenes, characters, topic)
    elif "storybook" in style_normalized:
        svg = render_storybook_svg(title, concept, scene_number, total_scenes, characters, topic)
    elif "cartoon" in style_normalized:
        svg = render_cartoon_svg(title, concept, scene_number, total_scenes, characters, topic)
    else:  # Minimal Illustration
        svg = render_minimal_svg(title, concept, scene_number, total_scenes, characters, topic)

    if output_path:
        output_path.parent.mkdir(parents=True, exist_ok=True)
        with open(output_path, "w", encoding="utf-8") as f:
            f.write(svg)

    return svg


def get_mock_story(topic: str, profile: LearnerProfile) -> Story:
    """Generates a high-quality pedagogical storyboard tailored to topic, audience, and visual style."""
    story_id = str(uuid.uuid4())[:8]
    now = datetime.datetime.now(datetime.timezone.utc).isoformat()
    cat = get_topic_category(topic)

    is_comic = "comic" in profile.visual_style.lower()
    is_storybook = "storybook" in profile.visual_style.lower()
    is_cartoon = "cartoon" in profile.visual_style.lower()
    is_minimal = "minimal" in profile.visual_style.lower()

    if cat == "algorithms":
        if is_comic:
            title = "QUICKSORT: The Divide & Conquer Protocol!"
            summary = "POW! Dive into the comic action as our hero agents select a high-voltage Pivot element and partition unsorted arrays in record-breaking O(n log n) speed!"
        elif is_storybook:
            title = "The Enchanted Tale of the QuickSort Realm"
            summary = "Once upon a time in the Kingdom of Numbers, a wise Pivot Sage was chosen to divide the land in two, bringing perfect order through gentle recursion."
        elif is_cartoon:
            title = "QuickSort & The Bouncy Array Brigade!"
            summary = "Join the zany pointer crew on a high-energy animated cartoon adventure as they bounce across memory boxes and swap numbers into place!"
        else:
            title = "QuickSort: In-Place Divide-and-Conquer Architecture"
            summary = "A formal computational specification of recursive array partitioning, pivot selection heuristics, and O(n log n) complexity bounds."

        characters = [
            Character(
                id="char_pivot",
                name="Captain Pivot" if is_comic else "Sage Pivot" if is_storybook else "Pivot-Bot" if is_cartoon else "PIVOT_REG",
                role="Anchor / Partition Reference",
                personality="Decisive, central, and stabilizing",
                appearance="A bold golden anchor character with index coordinates",
                clothing="Amber computational uniform",
                color_palette=["#F59E0B", "#FBBF24", "#FEF3C7"],
                visual_prompt_identity="a bold golden pointer character named Pivot with index coordinates",
                teaching_role="Acts as the comparison baseline splitting arrays into smaller and larger partitions"
            ),
            Character(
                id="char_pointer",
                name="Speedy Pointer" if is_comic else "Navigator" if is_storybook else "Scanner-Dog" if is_cartoon else "SCAN_PTR",
                role="Two-Way Index Navigator",
                personality="Fast, systematic, and dual-pointer strategist",
                appearance="An energetic cyan dual-pointer indicator scanning memory indices",
                clothing="Teal data visor",
                color_palette=["#10B981", "#059669", "#D1FAE5"],
                visual_prompt_identity="an energetic cyan scanner character named Pointer with high-speed memory indicators",
                teaching_role="Executes the in-place linear scan and swaps out-of-order array elements"
            )
        ]

        learning_objectives = [
            LearningObjective(id="obj_1", concept="Pivot Selection", description="Understand how selecting a pivot element partitions unsorted arrays.", bloom_level="Understand"),
            LearningObjective(id="obj_2", concept="In-Place Partitioning", description="Examine how left and right pointers swap elements around the pivot in O(n) time.", bloom_level="Apply"),
            LearningObjective(id="obj_3", concept="Recursive Tree Depth", description="Analyze the binary recursion tree branching to logarithmic depth log2(n).", bloom_level="Analyze"),
            LearningObjective(id="obj_4", concept="Computational Complexity", description="Evaluate average-case O(n log n) vs worst-case O(n^2) performance.", bloom_level="Evaluate"),
        ]

        def get_algo_narration(scene_idx: int) -> str:
            if scene_idx == 0:
                if is_comic: return "MEANWHILE IN THE MEMORY REGISTERS: Captain Pivot steps forward to establish the comparison baseline!"
                if is_storybook: return "Once upon a peaceful morning, the scattered numbers gathered at the castle gates to seek a wise pivot."
                if is_cartoon: return "WHOOSH! A wild jumble of numbers rolls into the cartoon lab! Time to pick a lucky pivot!"
                return "INITIAL STATE: Unsorted array memory sequence initialized; pivot element chosen as comparison baseline."
            elif scene_idx == 1:
                if is_comic: return "SCANNER ENGAGED: Speedy Pointer locks onto the left and right memory boundaries to scan values!"
                if is_storybook: return "The gentle navigators walked the winding path, checking each number with care."
                if is_cartoon: return "BEEP BOOP! Scanner-Dog sniffs out the numbers and flags who goes where!"
                return "BOUNDARY SETUP: Left and right index pointers initialized to traverse the array in O(n) time."
            elif scene_idx == 2:
                if is_comic: return "BAM! Speedy Pointer sweeps across indices, swapping smaller numbers to the left flank!"
                if is_storybook: return "With a gentle wave of the wand, smaller numbers danced to the left while larger ones stepped to the right."
                if is_cartoon: return "SWAP-O-RAMA! Pointers zoom back and forth at lightning speed, sorting little and big numbers!"
                return "LINEAR PARTITION: Two-pointer scan partitions elements into <= Pivot and > Pivot in O(n) time."
            elif scene_idx == 3:
                if is_comic: return "LOCKDOWN: Captain Pivot permanently locks into its exact sorted index slot!"
                if is_storybook: return "The Pivot Sage found its forever throne, perfectly nestled between the two kingdoms."
                if is_cartoon: return "CLICK! Pivot-Bot snaps right into the center of the playground!"
                return "PIVOT PLACEMENT: Pivot is swapped into its final sorted position between partitions."
            elif scene_idx == 4:
                if is_comic: return "DIVIDE AND CONQUER STRIKE! The array splits into two parallel sub-battles running simultaneously!"
                if is_storybook: return "Like two enchanted paths winding through the forest, each half solved its own quest in quiet harmony."
                if is_cartoon: return "DOUBLE TROUBLE! The array splits into two cute mini-arrays that sort themselves like magic!"
                return "RECURSION TREE: Recurrence relation T(n) = 2T(n/2) + O(n) reaches logarithmic base cases."
            elif scene_idx == 5:
                if is_comic: return "BASE CASE HIT: Subarrays of size 1 and 0 return instantly without extra work!"
                if is_storybook: return "When a kingdom had but a single citizen, its story was already complete."
                if is_cartoon: return "TINY BITS! Single number boxes need no swaps—they are already happy!"
                return "BASE CASES: Recursion terminates at leaves of size <= 1 in O(1) time."
            elif scene_idx == 6:
                if is_comic: return "STACK UNWINDING: Recursive calls resolve back up the call stack with zero memory leaks!"
                if is_storybook: return "Each solved puzzle wove back into the grand tapestry of the kingdom."
                if is_cartoon: return "ZOOM! All the mini-problems click back together into one giant victory!"
                return "STACK RESOLUTION: Subproblem results consolidate in-place with O(log n) stack memory."
            else:
                if is_comic: return "MISSION ACCOMPLISHED: The entire array locks into pristine ascending order in record O(n log n) time!"
                if is_storybook: return "And so, through the gentle art of divide-and-conquer, the kingdom lived in perfect mathematical order."
                if is_cartoon: return "HOORAY! All the numbers celebrate in a tidy row from 0 to 9 without using any extra memory!"
                return "CONVERGENCE: In-place sorted array achieved with O(n log n) average time complexity."

        scenes_data = [
            (
                "Unsorted Array & Pivot Selection",
                "Pivot Selection",
                "Hook the learner with the initial unsorted array state and pivot selection.",
                get_algo_narration(0),
                [
                    DialogueLine(speaker=characters[0].name, text="I'll serve as the reference value! Everything smaller goes left, larger goes right!"),
                    DialogueLine(speaker=characters[1].name, text="Initializing left pointer i and right pointer j for memory scan!")
                ],
                "Schematic diagram of an unsorted memory array showing pivot element selection.",
                f"{profile.visual_style} style diagram of an unsorted array with pivot element highlighted.",
                [characters[0].name, characters[1].name],
                SceneExplanation(
                    what_is_happening="The algorithm designates a pivot value to divide the unsorted sequence into two relative sets.",
                    concept_learned="Pivot selection establishes the dividing boundary for in-place comparison.",
                    why_it_matters="A well-chosen pivot ensures balanced recursive subproblems.",
                    key_takeaway="The pivot acts as the benchmark that all other elements compare against."
                )
            ),
            (
                "Two-Pointer Boundary Scanning",
                "Pointer Initialization",
                "Initialize index scanners to compare array elements against the pivot.",
                get_algo_narration(1),
                [
                    DialogueLine(speaker=characters[1].name, text="Scanner pointers are scanning the array from both ends simultaneously!"),
                    DialogueLine(speaker=characters[0].name, text="Compare each element with my pivot value!")
                ],
                "Diagram showing dual scanner pointers scanning array indices.",
                f"{profile.visual_style} style diagram showing boundary scanner pointers.",
                [characters[0].name, characters[1].name],
                SceneExplanation(
                    what_is_happening="Two pointers scan the array indices from opposite ends to find elements that violate the partition condition.",
                    concept_learned="Dual-pointer index traversal minimizes memory access cycles.",
                    why_it_matters="Scanning from both ends allows swapping out-of-order pairs in a single linear pass.",
                    key_takeaway="Two-pointer indexing is the key mechanism enabling in-place partitioning."
                )
            ),
            (
                "Two-Way Linear Partitioning",
                "In-Place Partitioning",
                "Explain the two-pointer scan swapping elements around the pivot in O(n) time.",
                get_algo_narration(2),
                [
                    DialogueLine(speaker=characters[1].name, text="Swapping out-of-place values! Left partition now holds all values <= Pivot!"),
                    DialogueLine(speaker=characters[0].name, text="I now prepare to step into my permanent index position!")
                ],
                "Diagram of two-way array partitioning showing elements separated into left and right sub-arrays.",
                f"{profile.visual_style} style diagram showing linear partitioning pass with elements <= pivot and > pivot.",
                [characters[0].name, characters[1].name],
                SceneExplanation(
                    what_is_happening="Pointers scan the array in a single linear pass (O(n)), swapping elements to their appropriate side of the pivot.",
                    concept_learned="Lomuto/Hoare partitioning arranges sub-arrays without allocating extra auxiliary memory arrays.",
                    why_it_matters="In-place swapping gives QuickSort its exceptional cache locality and practical speed.",
                    key_takeaway="Partitioning takes linear time O(n) and places smaller values left, larger values right."
                )
            ),
            (
                "Permanent Pivot Placement",
                "Pivot Slot Locking",
                "Lock the pivot element into its final sorted index position.",
                get_algo_narration(3),
                [
                    DialogueLine(speaker=characters[0].name, text="I am now in my final sorted position! I will never need to move again!"),
                    DialogueLine(speaker=characters[1].name, text="The array is successfully split into two independent sub-arrays!")
                ],
                "Diagram showing the pivot securely seated in its permanent sorted slot.",
                f"{profile.visual_style} style diagram showing pivot locked in place.",
                [characters[0].name, characters[1].name],
                SceneExplanation(
                    what_is_happening="The pivot element is swapped with the partition boundary, securing its permanent sorted index.",
                    concept_learned="Once placed, the pivot element requires no further comparisons in subsequent recursion steps.",
                    why_it_matters="Guaranteed placement reduces the problem size with each recursive invocation.",
                    key_takeaway="Every partition step permanently solves the location of at least one element."
                )
            ),
            (
                "Recursive Divide & Conquer Tree",
                "Recursive Tree Depth",
                "Showcase the binary recursion tree branching down to base cases.",
                get_algo_narration(4),
                [
                    DialogueLine(speaker=characters[1].name, text="Subarrays left and right are now recursively partitioned independently!"),
                    DialogueLine(speaker=characters[0].name, text="Each recursion level takes O(n) work across log2(n) total tree levels.")
                ],
                "Tree diagram displaying recursive binary branching of QuickSort subproblems.",
                f"{profile.visual_style} style recursion tree diagram of QuickSort branching down to base cases.",
                [characters[0].name, characters[1].name],
                SceneExplanation(
                    what_is_happening="The algorithm recursively applies the partition subroutine to each subproblem until reaching arrays of size 1.",
                    concept_learned="Divide-and-conquer reduces an O(n^2) naive comparison problem into log2(n) tree levels.",
                    why_it_matters="Logarithmic tree depth enables blazing fast sorting on massive datasets.",
                    key_takeaway="T(n) = 2T(n/2) + O(n) leads to O(n log n) total operations."
                )
            ),
            (
                "Base Case Termination",
                "Base Case Handling",
                "Demonstrate how recursion terminates when subarray length is <= 1.",
                get_algo_narration(5),
                [
                    DialogueLine(speaker=characters[1].name, text="Single element subarrays are trivially sorted by definition!"),
                    DialogueLine(speaker=characters[0].name, text="Recursion stops and returns control back up the call stack!")
                ],
                "Diagram showing single element leaf nodes returning from recursion.",
                f"{profile.visual_style} style diagram showing base case termination.",
                [characters[0].name, characters[1].name],
                SceneExplanation(
                    what_is_happening="Subarrays of size 0 or 1 are already sorted, ending recursive branching.",
                    concept_learned="Base cases provide the anchor condition preventing infinite recursion.",
                    why_it_matters="Clean base cases guarantee algorithm correctness and termination.",
                    key_takeaway="Base case validation ensures recursion stops cleanly in O(1) time per leaf."
                )
            ),
            (
                "Stack Resolution & Unwinding",
                "Call Stack Management",
                "Illustrate recursive stack frames resolving with minimal auxiliary memory.",
                get_algo_narration(6),
                [
                    DialogueLine(speaker=characters[0].name, text="Stack frames unwind cleanly! Space complexity remains tightly bound at O(log n)."),
                    DialogueLine(speaker=characters[1].name, text="All partitioned sections seamlessly blend into the ordered array!")
                ],
                "Diagram showing call stack frames returning and memory freeing.",
                f"{profile.visual_style} style diagram showing stack resolution.",
                [characters[0].name, characters[1].name],
                SceneExplanation(
                    what_is_happening="The call stack unwinds as subproblems complete, releasing frame allocations.",
                    concept_learned="QuickSort uses only O(log n) auxiliary stack space for recursion frames.",
                    why_it_matters="Minimal memory footprint makes it ideal for memory-constrained production environments.",
                    key_takeaway="In-place design keeps memory overhead logarithmic rather than linear."
                )
            ),
            (
                "In-Place Array Convergence",
                "Computational Complexity",
                "Synthesize the fully sorted output array and complexity bounds.",
                get_algo_narration(7),
                [
                    DialogueLine(speaker=characters[0].name, text="All subproblems have converged—the array is completely sorted!"),
                    DialogueLine(speaker=characters[1].name, text="Average time complexity: O(n log n) with only O(log n) stack memory!")
                ],
                "Completed in-place sorted array with complexity benchmark badges.",
                f"{profile.visual_style} style final sorted array diagram with O(n log n) complexity verification.",
                [characters[0].name, characters[1].name],
                SceneExplanation(
                    what_is_happening="All recursive subarrays finish their local ordering, leaving the global array sorted in-place.",
                    concept_learned="QuickSort achieves optimal O(n log n) average runtime with minimal memory overhead.",
                    why_it_matters="It is one of the most widely implemented sorting algorithms in standard libraries worldwide.",
                    key_takeaway="QuickSort combines in-place cache efficiency with O(n log n) divide-and-conquer power."
                )
            )
        ]

        learning_summary = [
            "QuickSort chooses a pivot element to partition numbers into smaller and larger subsets.",
            "Partitioning runs in linear O(n) time by swapping elements in-place with two pointers.",
            "The algorithm divides recursively, creating a tree of depth log2(n).",
            "Average runtime is O(n log n) with excellent cache performance and low memory overhead.",
            "Divide-and-conquer principles form the foundation of efficient computer science algorithms."
        ]

    # --------------------------------------------------------------------------
    # SPECIALIZED DOMAIN HANDLERS WITH DEEP AGE & DIFFICULTY ADAPTATION
    # --------------------------------------------------------------------------
    is_young = "6" in profile.age_group or "9" in profile.age_group or profile.difficulty == "Beginner"
    is_adv = "College" in profile.age_group or "Adult" in profile.age_group or profile.difficulty == "Advanced"

    if cat == "biology":
        if is_comic:
            title = f"{topic.upper()}: Solar Photon Protocol!"
            summary = "POW! Dive into the thylakoid reaction chamber as photon blasts split water molecules, launch high-energy electron streams, and power the glucose factory!"
        elif is_storybook:
            title = f"The Enchanted Tale of the Sunlit Leaf"
            summary = "Once upon a gentle morning, tiny green guardians in the heart of a leaf welcomed beams of sunlight to weave sweet energy and fresh breath for the forest."
        elif is_cartoon:
            title = f"The Super Bouncy Plant Power Show!"
            summary = "Join Sunny the Photon and Penny the Plant Cell as they zoom through chloroplast tunnels and cook up delicious plant food with bubbly oxygen balloons!"
        else:
            title = f"Photosynthesis: Biocatalytic Phototransduction"
            summary = "A formal biochemical breakdown of Z-scheme electron transport, photolysis, proton chemiosmosis via ATP Synthase, and RuBisCO carbon fixation."

        characters = [
            Character(
                id="char_1",
                name="Sunny the Photon" if is_young else "Captain Photon" if is_comic else "Solar Beam" if is_storybook else "QUANTUM_PHOTON_680",
                role="Energy Carrier / Quantum Catalyst",
                personality="Vibrant, energetic, and swift",
                appearance="A glowing golden solar ray with light-wave sparkles",
                clothing="Brilliant golden spectral mantle",
                color_palette=["#F59E0B", "#FBBF24", "#FEF3C7"],
                visual_prompt_identity="a glowing golden photon character named Sunny with solar wave energy",
                teaching_role="Excites reaction center electrons in Photosystem II"
            ),
            Character(
                id="char_2",
                name="Penny the Plant Cell" if is_young else "Thylakoid Guard" if is_comic else "Leaf Sage" if is_storybook else "CHLOROPLAST_STROMA",
                role="Biocatalytic Matrix",
                personality="Wise, nurturing, and systematic",
                appearance="A vibrant emerald green chloroplast organelle with thylakoid stacks",
                clothing="Green bio-catalyst tunic",
                color_palette=["#10B981", "#059669", "#D1FAE5"],
                visual_prompt_identity="a vibrant emerald green plant cell character with thylakoid patterns",
                teaching_role="Facilitates water photolysis and Calvin Cycle sugar synthesis"
            )
        ]

        learning_objectives = [
            LearningObjective(id="obj_1", concept="Photon Absorption & Chlorophyll", description="How chlorophyll pigments absorb sunlight wavelengths." if is_young else "Excitation of P680 reaction centers via resonance energy transfer.", bloom_level="Remember"),
            LearningObjective(id="obj_2", concept="Photolysis of Water", description="Splitting water into fresh oxygen and hydrogen." if is_young else "Enzymatic photolysis: 2H2O -> 4H+ + 4e- + O2 by the oxygen-evolving complex.", bloom_level="Understand"),
            LearningObjective(id="obj_3", concept="Electron Transport & ATP Synthesis", description="Zooming electrons through the leaf power plant to charge batteries." if is_young else "Proton translocation building electrochemical gradient driving ATP Synthase chemiosmosis.", bloom_level="Apply"),
            LearningObjective(id="obj_4", concept="Calvin Cycle Carbon Fixation", description="Combining invisible air with plant power to bake sweet glucose sugar." if is_young else "RuBisCO-catalyzed carbon fixation converting CO2 into G3P and hexose sugars.", bloom_level="Analyze"),
        ]

        scenes_data = [
            (
                "Sunlight Hook & Chloroplast Entry",
                "Light Influx",
                "Hook the learner with sunlight hitting the leaf surface.",
                "LOOK OUT! A beam of warm sunshine lands right on our leaf friend!" if is_young else "MEANWHILE AT THE THYLAKOID SURFACE: Solar photons bombard the antenna complex!" if is_comic else "Once upon a dewy dawn, golden rays kissed the emerald leaves." if is_storybook else "PHOTON INFLUX: Solar radiation at 680nm wavelength penetrates the mesophyll boundary layer.",
                [
                    DialogueLine(speaker=characters[0].name, text="Here comes the sunlight! Time to wake up the green chloroplast factory!" if is_young else "Photon wavepacket delivered! Antenna complexes absorbing resonance energy at 680nm!"),
                    DialogueLine(speaker=characters[1].name, text="Chlorophyll antennas are green and ready to catch the light rays!" if is_young else "Reaction center P680 energized. Preparing primary electron acceptor coupling.")
                ],
                "Cutaway schematic of leaf cell showing sunlight entering chloroplast organelle.",
                f"{profile.visual_style} style diagram of chloroplast thylakoid absorbing sunlight.",
                [characters[0].name, characters[1].name],
                SceneExplanation(
                    what_is_happening="Sunlight shines onto the green leaf, giving energy to the plant." if is_young else "Photons hit chlorophyll pigments in Photosystem II, exciting ground-state electrons.",
                    concept_learned="Leaves catch sunlight with green chlorophyll to start making food." if is_young else "Resonance energy transfer channels electromagnetic energy into P680 reaction centers.",
                    why_it_matters="Without sunshine, plants cannot grow or make food for animals." if is_young else "Light harvesting is the primary thermodynamic gateway powering terrestrial life.",
                    key_takeaway="Sunlight is the starting energy source for all plant food." if is_young else "Photon absorption initiates the light-dependent photochemical cascade."
                )
            ),
            (
                "Water Splitting (Photolysis) & Oxygen Release",
                "Water Photolysis",
                "Show how water is split into hydrogen and breathable oxygen.",
                "SPLISH SPLASH! Water drops break apart, making bubbly oxygen for us to breathe!" if is_young else "ZAP! The oxygen-evolving complex shatters H2O into high-energy electrons!" if is_comic else "The leaf drank pure dew and released a sweet breath of oxygen into the sky." if is_storybook else "PHOTOLYSIS CATALYSIS: Mn4CaO5 cluster oxidizes 2H2O into 4 protons, 4 electrons, and O2 gas.",
                [
                    DialogueLine(speaker=characters[1].name, text="We split a water drop! Look at the fresh oxygen bubble float up!" if is_young else "Water oxidation verified: Oxygen by-product vented via stomatal pores!"),
                    DialogueLine(speaker=characters[0].name, text="Those freed electrons are jumping into the power line!" if is_young else "Four electrons released into the plastoquinone transport chain.")
                ],
                "Diagram of water molecule H2O splitting into hydrogen ions and oxygen O2 gas.",
                f"{profile.visual_style} style diagram showing water photolysis and oxygen release.",
                [characters[0].name, characters[1].name],
                SceneExplanation(
                    what_is_happening="Water is split inside the leaf to release fresh oxygen air." if is_young else "Water is enzymatically cleaved, replenishing reaction center electrons and releasing O2.",
                    concept_learned="Plants turn water into oxygen that humans and animals breathe." if is_young else "Photolysis provides the reducing equivalents needed for downstream biochemical synthesis.",
                    why_it_matters="Every breath of clean oxygen we take comes from this water-splitting step." if is_young else "Biogenic oxygen generated by photolysis created Earth's aerobic atmosphere.",
                    key_takeaway="Water splitting produces the oxygen in Earth's atmosphere." if is_young else "2H2O -> 4H+ + 4e- + O2 is the foundation of aerobic planetary equilibrium."
                )
            ),
            (
                "The Electron Transport Chain (ETC)",
                "Electron Transport",
                "Follow high-energy electrons as they travel through the membrane.",
                "WEEEEE! Electrons zoom down the super slide, pumping hydrogen helpers inside!" if is_young else "SPEEDWAY SURGE: Cytochrome b6f pumps proton fuel across the membrane barrier!" if is_comic else "Like a sparkling river, tiny sparks danced along the enchanted bridges." if is_storybook else "ELECTRON TRANSPORT: Plastoquinone and Cytochrome b6f translocate protons into thylakoid lumen.",
                [
                    DialogueLine(speaker=characters[0].name, text="Look at those electrons race down the track!" if is_young else "Redox potential flowing through plastocyanin to Photosystem I!"),
                    DialogueLine(speaker=characters[1].name, text="Every electron that zooms by pumps extra hydrogen into our bubble tank!" if is_young else "Proton gradient Delta-pH building across the thylakoid bilayer.")
                ],
                "Membrane schematic showing electrons traveling through cytochrome complexes.",
                f"{profile.visual_style} style diagram of thylakoid electron transport chain.",
                [characters[0].name, characters[1].name],
                SceneExplanation(
                    what_is_happening="Electrons ride a tiny track inside the cell to move energy along." if is_young else "Electrons pass through redox carriers, pumping H+ ions into the lumen to build an electrochemical gradient.",
                    concept_learned="Energy travels like an electric wire inside the plant cell." if is_young else "Sequential redox reactions convert electron potential energy into a proton motive force.",
                    why_it_matters="This is how the cell stores energy before baking sugar." if is_young else "Proton gradients represent universal bioenergetic intermediates across all domains of life.",
                    key_takeaway="Electron flow builds up energy inside the plant cell." if is_young else "Electron transport establishes the proton gradient required for ATP synthesis."
                )
            ),
            (
                "ATP Synthase Turbine & Chemical Power Charging",
                "ATP Synthesis",
                "Illustrate the rotary motor of ATP Synthase synthesizing cellular fuel.",
                "SPIN SPIN SPIN! The tiny water turbine spins round and charges up battery packs!" if is_young else "TURBO CHARGE: ATP Synthase rotates at 9,000 RPM synthesizing cellular fuel!" if is_comic else "A magical golden mill turned in the breeze, creating glowing crystals of life." if is_storybook else "CHEMIOSMOSIS: Proton flux drives rotary catalytic domain of ATP Synthase generating ATP & NADPH.",
                [
                    DialogueLine(speaker=characters[1].name, text="The turbine is spinning fast! We made fresh ATP energy batteries!" if is_young else "Chemiosmotic coupling complete: ADP phosphorylated to ATP; NADP+ reduced to NADPH."),
                    DialogueLine(speaker=characters[0].name, text="Now we have all the power packs we need to make sweet sugar!" if is_young else "High-energy biochemical carriers ready for the stroma carbon fixation cycle.")
                ],
                "Rotary turbine diagram of ATP Synthase generating ATP molecules.",
                f"{profile.visual_style} style diagram of ATP Synthase molecular turbine.",
                [characters[0].name, characters[1].name],
                SceneExplanation(
                    what_is_happening="A tiny molecular windmill spins to charge energy batteries for the plant." if is_young else "Protons rush through ATP Synthase, driving conformational changes that phosphorylate ADP into ATP.",
                    concept_learned="Plants create chemical battery packs called ATP using water pressure." if is_young else "Chemiosmotic coupling converts physical proton pressure into chemical bond energy.",
                    why_it_matters="ATP powers everything in living organisms, from growing leaves to running animals." if is_young else "ATP and NADPH are the universal chemical currencies required for anabolic reactions.",
                    key_takeaway="ATP Synthase spins like a motor to make cellular fuel." if is_young else "Chemiosmosis links proton electrochemical gradients to ATP generation."
                )
            ),
            (
                "The Calvin Cycle (Baking Sugar in the Stroma)",
                "Carbon Fixation",
                "Show CO2 air being fixed into sweet glucose sugar.",
                "STIR THE POT! The chef mixes air bubbles and energy to bake sweet plant sugar!" if is_young else "SYNTHESIS CHAMBER: RuBisCO captures carbon dioxide and welds it into glucose!" if is_comic else "The gentle woodland hearth transformed invisible air into sweet golden nectar." if is_storybook else "CALVIN CYCLE: RuBisCO catalyzes carbon fixation of CO2 into 3-PGA, reduced to G3P and Glucose (C6H12O6).",
                [
                    DialogueLine(speaker=characters[1].name, text="We grabbed carbon dioxide from the air and made yummy glucose sugar!" if is_young else "RuBisCO carboxylase activity confirmed: 6 CO2 molecules fixed into 1 Glucose hexose!"),
                    DialogueLine(speaker=characters[0].name, text="The plant can now grow tall and make yummy fruits and flowers!" if is_young else "Glucose polymers assemble into cellulose cell walls and starch reserves.")
                ],
                "Cycle diagram of Calvin Cycle turning CO2 and ATP into glucose C6H12O6.",
                f"{profile.visual_style} style diagram of Calvin Cycle and glucose output.",
                [characters[0].name, characters[1].name],
                SceneExplanation(
                    what_is_happening="The plant mixes air and energy batteries together to create sugar food." if is_young else "The light-independent reactions in the stroma utilize ATP and NADPH to reduce CO2 into glucose.",
                    concept_learned="Plants turn invisible air into solid food and wood through photosynthesis." if is_young else "Carbon fixation converts inorganic atmospheric carbon into organic biomolecules.",
                    why_it_matters="All the food we eat, from apples to bread, begins with this carbon-fixing step." if is_young else "The Calvin Cycle is the biological bridge converting atmospheric carbon into the global biosphere.",
                    key_takeaway="Plants turn sunlight and air into solid food." if is_young else "6CO2 + 6H2O + Light -> C6H12O6 + 6O2 captures solar energy in carbohydrate bonds."
                )
            ),
            (
                "Global Life & Biosphere Impact",
                "Biosphere Integration",
                "Synthesize how photosynthesis sustains the whole planet.",
                "HOORAY! Plants give us fresh air to breathe and yummy food to eat every single day!" if is_young else "MISSION COMPLETE: The green engine of Earth sustains all living organisms across the globe!" if is_comic else "And so the great forest sang in harmony, cradled by the eternal gift of the sun." if is_storybook else "BIOSPHERIC EQUILIBRIUM: Primary productivity sustains Earth's trophic web and atmospheric oxygen cycle.",
                [
                    DialogueLine(speaker=characters[0].name, text="Now you know how plants turn sunshine into life for everyone!" if is_young else "Photosynthesis is the fundamental thermodynamic driver of terrestrial and marine ecosystems."),
                    DialogueLine(speaker=characters[1].name, text="Let's protect our green trees and plants so Earth stays healthy!" if is_young else "Conserving forested biomes is critical for global carbon sequestration and climate stabilization.")
                ],
                "Planetary overview diagram showing plant forests supplying oxygen and food.",
                f"{profile.visual_style} style global biosphere diagram.",
                [characters[0].name, characters[1].name],
                SceneExplanation(
                    what_is_happening="We see how green plants keep our entire planet alive and happy." if is_young else "The global photosynthetic flux of ~100 billion metric tons of carbon annually sustains the biosphere.",
                    concept_learned="Plants are nature's solar power factories that support all animal life." if is_young else "Primary producers form the thermodynamic base of all food webs and biogeochemical cycles.",
                    why_it_matters="Taking care of plants keeps our air clean and our climate balanced." if is_young else "Understanding photosynthetic kinetics informs agricultural yield optimization and artificial photosynthesis.",
                    key_takeaway="Photosynthesis connects the sun, plants, and all living things on Earth." if is_young else "Photosynthesis drives planetary habitability by coupling solar flux to organic carbon synthesis."
                )
            )
        ]

        learning_summary = [
            "Plants absorb sunlight photons using green chlorophyll pigments inside chloroplasts." if is_young else "Chlorophyll pigments in Photosystem II absorb photon resonance energy at 680nm.",
            "Water is split into fresh oxygen gas and hydrogen ions during photolysis.",
            "Electron transport creates a proton gradient that spins the ATP Synthase turbine.",
            "The Calvin Cycle uses ATP energy to turn atmospheric carbon dioxide into glucose sugar (C6H12O6).",
            "Photosynthesis provides the oxygen we breathe and the primary food source for all life on Earth."
        ]

    elif cat == "ai_tech":
        if is_comic:
            title = f"{topic.upper()}: Neural Gradient Strike!"
            summary = "POW! Matrix weights ignite across neural hidden layers as backpropagation computes loss error gradients and optimizes synaptic connections at lightspeed!"
        elif is_storybook:
            title = "The Enchanted Loom of Neural Thoughts"
            summary = "Once upon a realm of mathematics, interconnected nodes whispered numbers across layers, learning from mistakes through gentle weight adjustments."
        elif is_cartoon:
            title = "The Wacky Robot Brain Training Show!"
            summary = "Join Byte the Data Bot and Vector the Robot Dog as they train a playful robot brain to recognize pictures by tuning colorful weight knobs!"
        else:
            title = f"{topic.title()}: Architectural Specification & Optimization"
            summary = "A formal mathematical specification of multilayer perceptron architectures, non-linear activation topologies, loss manifolds, and backpropagation gradients."

        characters = [
            Character(
                id="char_1",
                name="Byte the Data Bot" if is_young else "Captain Vector" if is_comic else "Weaver of Numbers" if is_storybook else "ACTIVATION_TENSOR",
                role="Signal Transformer / Forward Pass Leader",
                personality="Analytical, precise, and fast",
                appearance="A glowing cyan digital node with pulsing vector connectors",
                clothing="Cyan data armor",
                color_palette=["#06B6D4", "#0891B2", "#CFFAFE"],
                visual_prompt_identity="a glowing cyan digital node character named Byte with neural vector lines",
                teaching_role="Transmits input signals and applies non-linear ReLU activation functions"
            ),
            Character(
                id="char_2",
                name="Vector the Robot Dog" if is_young else "Gradient Ranger" if is_comic else "Balance Guide" if is_storybook else "OPTIMIZER_ADAM",
                role="Loss Minimizer / Backpropagation Agent",
                personality="Persistent, corrective, and mathematical",
                appearance="An energetic amber robot companion with backprop gradient gauges",
                clothing="Amber optimizer gear",
                color_palette=["#F59E0B", "#D97706", "#FEF3C7"],
                visual_prompt_identity="an energetic amber robot companion named Vector with gradient dials",
                teaching_role="Calculates partial derivatives and updates connection weights"
            )
        ]

        learning_objectives = [
            LearningObjective(id="obj_1", concept="Input Vectors & Layers", description="How robot brains look at numbers and pictures." if is_young else "Linear projection of input feature vectors through weight matrices.", bloom_level="Remember"),
            LearningObjective(id="obj_2", concept="Activation Functions (ReLU)", description="Turning on the right light switches inside the brain." if is_young else "Non-linear thresholding f(x) = max(0,x) enabling universal function approximation.", bloom_level="Understand"),
            LearningObjective(id="obj_3", concept="Loss Surface & Error Estimation", description="Measuring how close the robot's guess was to the right answer." if is_young else "Cross-entropy loss calculation mapping predictions to high-dimensional cost manifolds.", bloom_level="Apply"),
            LearningObjective(id="obj_4", concept="Backpropagation & Gradient Descent", description="Turning the weight knobs backwards to get smarter with every try." if is_young else "Reverse-mode autodiff computing dL/dw via the multivariate chain rule.", bloom_level="Analyze"),
        ]

        scenes_data = [
            (
                "Input Vector Ingestion & Layer Connectivity",
                "Input Projection",
                "Introduce input features being fed into interconnected neurons.",
                "BEEP BOOP! The robot brain receives a picture of a cat made of tiny pixel numbers!" if is_young else "DATA INGESTION: High-dimensional feature vectors stream into the input layer!" if is_comic else "The loom received strands of light, each holding a fragment of knowledge." if is_storybook else "TENSOR INITIALIZATION: Input vector X in R^d mapped through weight matrix W1.",
                [
                    DialogueLine(speaker=characters[0].name, text="We're feeding numbers from the picture into our input nodes!" if is_young else "Input feature vector initialized with d=784 dimensions."),
                    DialogueLine(speaker=characters[1].name, text="Each node connects to the next layer with special weight wires!" if is_young else "Affine transformation: z = W1*X + b1 computed across hidden layer.")
                ],
                "Network diagram showing input layer nodes connecting to hidden layers.",
                f"{profile.visual_style} style neural network layer diagram.",
                [characters[0].name, characters[1].name],
                SceneExplanation(
                    what_is_happening="The computer brain takes in raw numbers like pixels from a photo." if is_young else "Input vectors are multiplied by parameter weight matrices and added to bias terms.",
                    concept_learned="Computers see the world as grids of numbers." if is_young else "Linear algebra operations form the computational bedrock of deep neural networks.",
                    why_it_matters="Turning real-world sights and sounds into numbers lets computers learn." if is_young else "Vectorization allows parallel matrix computation on modern GPUs.",
                    key_takeaway="Inputs are represented as numbers fed into connected nodes." if is_young else "Hidden layer representations transform input feature spaces into separable geometries."
                )
            ),
            (
                "Non-Linear Activation (ReLU) Firing",
                "Activation Thresholding",
                "Demonstrate how activation functions decide which neurons fire.",
                "CLICK! When the number is positive, the neuron lights up bright like a lightbulb!" if is_young else "THRESHOLD TRIGGER: ReLU activation f(x)=max(0,x) filters negative noise!" if is_comic else "Nodes that held truth sparkled with radiant light, while silent ones rested in shadow." if is_storybook else "NON-LINEARITY: Rectified Linear Unit f(z)=max(0,z) introduces non-convex decision boundaries.",
                [
                    DialogueLine(speaker=characters[0].name, text="If the score is above zero, I fire and pass the signal forward!" if is_young else "ReLU activation applied element-wise: max(0, z)."),
                    DialogueLine(speaker=characters[1].name, text="This helps the robot learn tricky patterns instead of just straight lines!" if is_young else "Non-linearities allow the network to approximate complex non-linear manifolds.")
                ],
                "Diagram of ReLU graph max(0,x) and active firing neurons.",
                f"{profile.visual_style} style diagram of ReLU activation function.",
                [characters[0].name, characters[1].name],
                SceneExplanation(
                    what_is_happening="Neurons decide whether to turn ON based on a math rule." if is_young else "Activation functions break linearity, allowing neural nets to model complex non-linear patterns.",
                    concept_learned="Without on/off switches, a robot brain could only draw simple straight lines." if is_young else "Non-linear activations satisfy the Universal Approximation Theorem.",
                    why_it_matters="This is what allows AI to recognize faces, cars, and handwriting." if is_young else "ReLU mitigates vanishing gradient problems common in deep architectures.",
                    key_takeaway="Activation functions allow neural networks to learn complex shapes." if is_young else "f(x) = max(0, x) enables deep representation learning without linear collapse."
                )
            ),
            (
                "Prediction vs Reality: Calculating the Error Loss",
                "Loss Calculation",
                "Measure prediction error using a loss function.",
                "UH OH! The robot guessed 'Dog' when the picture was a 'Cat'! Time to measure the mistake!" if is_young else "ERROR DETECTED: Prediction loss computed on the high-dimensional error surface!" if is_comic else "The loom compared its woven tapestry to the master design and saw where colors differed." if is_storybook else "LOSS MANIFOLD: Categorical cross-entropy loss L(y, y_hat) evaluated.",
                [
                    DialogueLine(speaker=characters[1].name, text="We made a mistake! Our error score is high, so we need to learn!" if is_young else "Loss L = -sum(y * log(y_hat)). Error vector computed."),
                    DialogueLine(speaker=characters[0].name, text="Don't worry, every mistake shows us exactly how to adjust the knobs!" if is_young else "Computing loss gradient vector nabla_W L to guide parameter updates.")
                ],
                "3D bowl-shaped loss surface showing current prediction point above minimum.",
                f"{profile.visual_style} style loss surface error diagram.",
                [characters[0].name, characters[1].name],
                SceneExplanation(
                    what_is_happening="The computer checks how wrong its guess was." if is_young else "A loss function calculates the mathematical distance between model predictions and ground-truth labels.",
                    concept_learned="Making mistakes gives the computer a score to guide its learning." if is_young else "Loss surfaces define optimization landscapes where minima represent optimal weights.",
                    why_it_matters="You can't get better if you don't measure how far off you are." if is_young else "Objective loss formulation dictates the optimization goal for the entire model.",
                    key_takeaway="Loss functions measure how far off predictions are from the truth." if is_young else "Loss quantification provides the scalar objective needed for gradient descent."
                )
            ),
            (
                "Backpropagation & Weight Tuning (Gradient Descent)",
                "Backpropagation",
                "Show gradients flowing backward through the chain rule to update weights.",
                "REVERSE GEAR! We turn the weight knobs backwards step-by-step so the next guess is closer!" if is_young else "CHAIN RULE REVERSE: Backprop gradients stream backward to update synaptic weights!" if is_comic else "Like ripples flowing back to the spring, gentle adjustments restored perfect harmony." if is_storybook else "BACKPROPAGATION: dL/dw_ij = dL/da * da/dz * dz/dw computed via chain rule; weights updated: w = w - eta * grad.",
                [
                    DialogueLine(speaker=characters[1].name, text="Turning each weight knob down the error hill with gradient descent!" if is_young else "Applying stochastic gradient update: W = W - alpha * nabla_W L."),
                    DialogueLine(speaker=characters[0].name, text="All connection weights are updated! The next guess will be super accurate!" if is_young else "Synaptic weights optimized. Training epoch complete with decreased loss.")
                ],
                "Reverse signal arrows propagating backwards through neural network weights.",
                f"{profile.visual_style} style backpropagation gradient diagram.",
                [characters[0].name, characters[1].name],
                SceneExplanation(
                    what_is_happening="The robot walks backwards through its brain, nudging every dial to make fewer mistakes." if is_young else "Backpropagation uses the calculus chain rule to calculate how much each weight contributed to the error.",
                    concept_learned="Learning means adjusting tiny connection strengths step-by-step." if is_young else "Reverse-mode automatic differentiation efficiently computes gradients in O(parameters) time.",
                    why_it_matters="This is the exact algorithm behind ChatGPT, self-driving cars, and facial recognition." if is_young else "Backpropagation enabled the deep learning revolution by making deep networks trainable.",
                    key_takeaway="Backpropagation tunes weights backward using gradient descent." if is_young else "Chain rule differentiation drives gradient descent optimization across all deep learning."
                )
            ),
            (
                "Generalization & Model Convergence",
                "Convergence",
                "Demonstrate the network reaching high accuracy on unseen test data.",
                "BULLSEYE! The robot brain now recognizes cats, dogs, and birds instantly without mistakes!" if is_young else "OPTIMIZATION LOCKED: Neural weights converge to global minimum with 99.4% accuracy!" if is_comic else "The woven tapestry shone with flawless brilliance, recognizing any pattern shown to it." if is_storybook else "CONVERGENCE: Validation loss reaches plateau; generalization bounds verified on test partition.",
                [
                    DialogueLine(speaker=characters[0].name, text="We trained our model! It can now recognize new pictures it has never seen before!" if is_young else "Model converged. Test accuracy: 99.4% across unseen test distribution."),
                    DialogueLine(speaker=characters[1].name, text="That's called generalization—learning the true rule, not just memorizing!" if is_young else "Regularization parameters prevent overfitting to training noise.")
                ],
                "Accuracy curve climbing to 99% while loss curve drops to near zero.",
                f"{profile.visual_style} style model convergence chart.",
                [characters[0].name, characters[1].name],
                SceneExplanation(
                    what_is_happening="The trained AI now easily recognizes brand-new pictures it has never seen." if is_young else "The network parameters have converged to an optimal configuration that generalizes well.",
                    concept_learned="Good learning means understanding the pattern, not just memorizing answers." if is_young else "Generalization ensures the model performs well on out-of-sample distributions.",
                    why_it_matters="AI systems must work reliably on new real-world data in medicine and robotics." if is_young else "Preventing overfitting is the central challenge of modern machine learning.",
                    key_takeaway="A well-trained neural network generalizes to brand new data." if is_young else "Convergence at a low loss minimum yields robust out-of-distribution inference."
                )
            ),
            (
                "Real-World Impact: AI in Society & Science",
                "Societal Application",
                "Synthesize how neural networks transform medicine, robotics, and discovery.",
                "HOORAY! Smart robot brains help doctors spot illnesses early and help cars drive safely!" if is_young else "FUTURE UNLOCKED: Neural architectures empower scientific discovery across astronomy, medicine, and robotics!" if is_comic else "And so, guided by wisdom and curiosity, the kingdom stepped into a radiant new age." if is_storybook else "SYSTEMIC SYNTHESIS: Deep architectures transform protein folding, climate modeling, and autonomous robotics.",
                [
                    DialogueLine(speaker=characters[0].name, text="From helping animals to exploring deep space, neural networks help us solve big problems!" if is_young else "Neural networks now fold proteins in AlphaFold and discover novel materials."),
                    DialogueLine(speaker=characters[1].name, text="Always remember to build AI that is helpful, fair, and kind to everyone!" if is_young else "Responsible AI stewardship requires alignment, fairness, and safety verification.")
                ],
                "Overview diagram showing neural networks powering medicine, robotics, and space science.",
                f"{profile.visual_style} style AI application overview diagram.",
                [characters[0].name, characters[1].name],
                SceneExplanation(
                    what_is_happening="We explore all the wonderful ways computer brains help our world." if is_young else "Deep neural networks are applied to complex scientific challenges like AlphaFold and autonomous vehicles.",
                    concept_learned="Neural networks are powerful tools that help humans understand nature and solve problems." if is_young else "Machine learning has become the foundational computational paradigm across modern science.",
                    why_it_matters="Understanding how AI works allows us to build a better, safer future." if is_young else "Technological mastery of AI architectures enables transformative scientific breakthroughs.",
                    key_takeaway="Neural networks learn from data to power modern discovery." if is_young else "Neural networks transform computational science through data-driven optimization."
                )
            )
        ]

        learning_summary = [
            "Neural networks take in numbers like picture pixels through connected input nodes.",
            "Activation functions like ReLU (max(0,x)) let neural networks learn complex patterns.",
            "Loss functions measure the mathematical error between predictions and true labels.",
            "Backpropagation uses the calculus chain rule to update connection weights with gradient descent.",
            "Well-trained neural networks generalize to solve real-world problems in medicine and science."
        ]

    elif cat == "physics_space":
        if is_comic:
            title = f"{topic.upper()}: Gravity Singularity Void!"
            summary = "POW! Journey past the gravitational event horizon where spacetime curves into extreme singularities, warping light, matter, and relativistic physics!"
        elif is_storybook:
            title = "The Celestial Legend of the Cosmic Well"
            summary = "Once upon the velvet tapestry of deep space, a fallen giant star woven from pure gravity bent the starlight into an enchanted cosmic well."
        elif is_cartoon:
            title = "The Wacky Cosmic Black Hole Adventure!"
            summary = "Join Cosmo the Astronaut and Orbit the Robot Satellite as they explore the most mysterious gravitational whirlpool in the cartoon universe!"
        else:
            title = f"{topic.title()}: Relativistic General Relativity Analysis"
            summary = "A formal astrophysical specification of gravitational collapse, Schwarzschild metrics, event horizon geometry, Doppler-beamed accretion, and Hawking radiation."

        characters = [
            Character(
                id="char_1",
                name="Cosmo the Astronaut" if is_young else "Captain Singularity" if is_comic else "Starlight Voyager" if is_storybook else "GEODESIC_PROBE",
                role="Space Explorer / Relativity Observer",
                personality="Brave, curious, and observant",
                appearance="An intrepid astronaut with high-tech cosmic sensors",
                clothing="Silver astrophysics spacesuit with glowing visor",
                color_palette=["#38BDF8", "#0284C7", "#E0F2FE"],
                visual_prompt_identity="an intrepid astronaut character named Cosmo with a silver spacesuit and blue cosmic visor",
                teaching_role="Observes gravitational time dilation and spacetime warping"
            ),
            Character(
                id="char_2",
                name="Orbit the Satellite" if is_young else "Quantum Probe" if is_comic else "Whispering Comet" if is_storybook else "SCHWARZSCHILD_METRIC",
                role="Gravitational Telemetry Agent",
                personality="Analytical, precise, and loyal",
                appearance="A floating sensor probe with gravitational wave detectors",
                clothing="Gold-plated radiation shielding",
                color_palette=["#F59E0B", "#D97706", "#FEF3C7"],
                visual_prompt_identity="a floating gold-plated satellite character named Orbit with telemetry antennae",
                teaching_role="Measures event horizon radii and relativistic Doppler shifts"
            )
        ]

        learning_objectives = [
            LearningObjective(id="obj_1", concept="Gravitational Collapse & Density", description="How massive stars shrink into super dense cosmic wells." if is_young else "Gravitational core collapse exceeding the Tolman-Oppenheimer-Volkoff limit.", bloom_level="Remember"),
            LearningObjective(id="obj_2", concept="Spacetime Curvature & Warping", description="How heavy gravity bends space like a heavy ball on a trampoline." if is_young else "Einstein field equations G_munu = 8pi G/c^4 T_munu curving Riemannian spacetime.", bloom_level="Understand"),
            LearningObjective(id="obj_3", concept="Event Horizon & Escape Velocity", description="The point of no return where even light cannot escape." if is_young else "Schwarzschild radius r_s = 2GM/c^2 where escape velocity equals speed of light c.", bloom_level="Apply"),
            LearningObjective(id="obj_4", concept="Accretion Disk & Hawking Radiation", description="Super hot glowing rings and tiny quantum particles evaporating." if is_young else "Relativistic Doppler beaming in magnetohydrodynamic accretion and quantum Hawking evaporation.", bloom_level="Analyze"),
        ]

        scenes_data = [
            (
                "Stellar Collapse & The Birth of an Abyss",
                "Stellar Collapse",
                "Show a supermassive star collapsing under its own immense gravity.",
                "LOOK UP! A giant star runs out of fuel and shrinks into an ultra-heavy cosmic ball!" if is_young else "CORE COLLAPSE: A 20-solar-mass star exhausts fusion fuel and implodes under immense gravity!" if is_comic else "When the great celestial star completed its long journey, it folded inward into silent wonder." if is_storybook else "STELLAR IMPLOSION: Degeneracy pressure fails; gravitational collapse accelerates past TOV limit.",
                [
                    DialogueLine(speaker=characters[0].name, text="The giant star is collapsing into a tiny point with mega-heavy gravity!" if is_young else "Stellar core density exceeding nuclear saturation. Metric tensor collapsing rapidly."),
                    DialogueLine(speaker=characters[1].name, text="Gravity is pulling everything inward with unstoppable force!" if is_young else "Inward gravitational acceleration overcoming all known repulsive forces.")
                ],
                "Diagram of massive star collapsing inward into a dense gravitational center.",
                f"{profile.visual_style} style stellar collapse diagram.",
                [characters[0].name, characters[1].name],
                SceneExplanation(
                    what_is_happening="A huge star runs out of fuel and crushes down into a tiny, super-heavy object." if is_young else "When a massive star exhausts nuclear fuel, gravity overcomes neutron degeneracy pressure, collapsing the core.",
                    concept_learned="When stars run out of energy, gravity squeezes them into super dense objects." if is_young else "Core collapse occurs when mass exceeds the Tolman-Oppenheimer-Volkoff limit (~2.17 solar masses).",
                    why_it_matters="This is how the most extreme objects in the universe are born." if is_young else "Stellar collapse represents the endpoint of stellar evolution for massive stars.",
                    key_takeaway="Black holes form when dying giant stars collapse under gravity." if is_young else "Gravitational collapse past critical density creates a black hole singularity."
                )
            ),
            (
                "Spacetime Curvature: The Trampoline of Space",
                "Spacetime Warping",
                "Illustrate Einstein's curved spacetime grid.",
                "BOING! Gravity bends space like a heavy bowling ball sitting on a rubber trampoline!" if is_young else "GRID WARP: Einstein field equations warp the 4D spacetime fabric into a steep funnel!" if is_comic else "The heavy celestial jewel pulled the starry fabric of the universe into a gentle whirlpool." if is_storybook else "RIEMANNIAN CURVATURE: Stress-energy tensor T_munu induces extreme geodesics in the metric g_munu.",
                [
                    DialogueLine(speaker=characters[0].name, text="Look at how space bends around the black hole! Even starlight has to curve!" if is_young else "Gravitational lensing confirmed: Light rays following curved null geodesics."),
                    DialogueLine(speaker=characters[1].name, text="Time is ticking slower down there near the heavy gravity!" if is_young else "Gravitational time dilation factor: dt_prime = dt * sqrt(1 - 2GM / (r * c^2)).")
                ],
                "Curved 3D coordinate grid funnel showing gravitational curvature.",
                f"{profile.visual_style} style spacetime curvature grid diagram.",
                [characters[0].name, characters[1].name],
                SceneExplanation(
                    what_is_happening="Heavy mass bends the space around it, making objects and light curve." if is_young else "Mass curves the 4D spacetime continuum according to Einstein's General Relativity.",
                    concept_learned="Gravity is not just a pull—it is the bending of space and time itself." if is_young else "Matter tells spacetime how to curve, and curved spacetime tells matter how to move.",
                    why_it_matters="This explains why planets orbit and why time runs slower near heavy objects." if is_young else "Spacetime curvature is confirmed by gravitational lensing and GPS satellite relativistic corrections.",
                    key_takeaway="Mass bends the fabric of space and time." if is_young else "Gravity is the curvature of spacetime described by Einstein's field equations."
                )
            ),
            (
                "The Event Horizon (Point of No Return)",
                "Event Horizon",
                "Define the Schwarzschild boundary where escape velocity exceeds light.",
                "STOP RIGHT THERE! This black sphere is the Point of No Return—not even speedy light can escape!" if is_young else "BOUNDARY REACHED: The Schwarzschild Event Horizon locks down all outward signals at r_s = 2GM/c^2!" if is_comic else "The threshold of night was drawn, where no beacon of light could ever journey back." if is_storybook else "EVENT HORIZON: Null hypersurface at r_s = 2GM/c^2 where escape velocity equals c.",
                [
                    DialogueLine(speaker=characters[1].name, text="Do not cross this line! The speed needed to escape is faster than the fastest light!" if is_young else "Radius r_s = 2.95 km per solar mass. Outward null cones tip past the vertical boundary."),
                    DialogueLine(speaker=characters[0].name, text="We'll stay safely outside and use our cameras to study the glowing accretion ring!" if is_young else "Maintaining stable orbit outside the innermost stable circular orbit (ISCO).")
                ],
                "Diagram of black sphere event horizon with radius r_s labelled.",
                f"{profile.visual_style} style event horizon diagram.",
                [characters[0].name, characters[1].name],
                SceneExplanation(
                    what_is_happening="The event horizon is the invisible boundary where gravity is so strong nothing can escape." if is_young else "The event horizon marks the boundary where the escape velocity equals the speed of light.",
                    concept_learned="Because nothing travels faster than light, anything crossing the event horizon can never return." if is_young else "The Schwarzschild radius r_s = 2GM/c^2 defines the event horizon for non-rotating black holes.",
                    why_it_matters="It is the boundary that separates our universe from the mystery inside the black hole." if is_young else "The event horizon shields outside observers from the naked singularity via Cosmic Censorship.",
                    key_takeaway="The event horizon is the point of no return in space." if is_young else "r_s = 2GM/c^2 marks the causal boundary where all future-directed paths point inward."
                )
            ),
            (
                "Glowing Accretion Disk & Relativistic Jets",
                "Accretion Physics",
                "Show superheated plasma orbiting at relativistic speeds.",
                "LOOK AT IT GLOW! Swirling gas spins super fast around the black hole and shines like a cosmic beacon!" if is_young else "PLASMA STORM: Accretion gas spirals at 0.5c, superheating to millions of degrees in X-rays!" if is_comic else "A radiant halo of golden fire spun around the velvet dark, lighting up the cosmos." if is_storybook else "RELATIVISTIC ACCRETION: Viscous dissipation in the accretion disk converts gravitational potential into X-rays.",
                [
                    DialogueLine(speaker=characters[0].name, text="Friction makes the swirling gas super hot and bright!" if is_young else "X-ray emission confirmed: Relativistic Doppler beaming brighter on the approaching side."),
                    DialogueLine(speaker=characters[1].name, text="Magnetic fields are shooting cosmic laser beams out of the top and bottom!" if is_young else "Blandford-Znajek mechanism launching collimated relativistic magnetic jets!")
                ],
                "Glowing orange accretion disk with relativistic jets shooting from poles.",
                f"{profile.visual_style} style accretion disk diagram.",
                [characters[0].name, characters[1].name],
                SceneExplanation(
                    what_is_happening="Gas falling toward the black hole rubs together, getting super hot and glowing brightly." if is_young else "Gas and dust form an accretion disk, where intense frictional and gravitational forces generate X-rays.",
                    concept_learned="Black holes themselves are dark, but the matter falling into them glows with incredible brightness." if is_young else "Accretion disks are the most efficient energy conversion mechanisms in the universe (~10-40% mc^2).",
                    why_it_matters="This bright glowing ring is how telescopes like the Event Horizon Telescope photograph black holes." if is_young else "Accretion powers quasars, the brightest active galactic nuclei across cosmological distances.",
                    key_takeaway="Swirling gas around black holes glows brightly before falling in." if is_young else "Accretion disks efficiently convert gravitational potential energy into electromagnetic radiation."
                )
            ),
            (
                "Singularity & Quantum Hawking Radiation",
                "Quantum Thermodynamics",
                "Explore the singularity core and Hawking radiation evaporation.",
                "TINY BUBBLES! Virtual quantum particles pop on the edge, causing the black hole to slowly evaporate!" if is_young else "QUANTUM SPARK: Hawking radiation particles escape the boundary, slowly evaporating the singularity!" if is_comic else "At the edge of dreams, tiny sparks of starlight whispered free into the night." if is_storybook else "HAWKING EVAPORATION: Quantum vacuum fluctuations at the horizon cause black hole mass loss dM/dt.",
                [
                    DialogueLine(speaker=characters[1].name, text="Tiny particle pairs pop into existence! One falls in, and the other escapes into space!" if is_young else "Hawking temperature T_H = hbar*c^3 / (8pi*G*M*k_B). Thermal blackbody spectrum detected."),
                    DialogueLine(speaker=characters[0].name, text="Over trillions of years, black holes slowly evaporate and return their energy to space!" if is_young else "Black hole thermodynamics connects General Relativity, Quantum Mechanics, and Information Theory.")
                ],
                "Quantum particle-antiparticle pair popping at the event horizon.",
                f"{profile.visual_style} style Hawking radiation quantum diagram.",
                [characters[0].name, characters[1].name],
                SceneExplanation(
                    what_is_happening="Tiny quantum particles near the edge can escape, causing black holes to very slowly evaporate." if is_young else "Quantum vacuum fluctuations near the horizon separate particle-antiparticle pairs, creating Hawking radiation.",
                    concept_learned="Even the heaviest black holes will eventually evaporate over immense spans of time." if is_young else "Hawking radiation demonstrates that black holes possess temperature, entropy, and thermodynamic properties.",
                    why_it_matters="This is the biggest puzzle in modern physics: bridging gravity with quantum mechanics." if is_young else "Resolving the Black Hole Information Paradox is central to developing a unified theory of Quantum Gravity.",
                    key_takeaway="Black holes slowly evaporate through quantum Hawking radiation." if is_young else "Hawking radiation links quantum field theory in curved spacetime with thermodynamics."
                )
            ),
            (
                "Cosmic Architects: Galactic Centers & Discovery",
                "Galactic Architecture",
                "Synthesize how supermassive black holes anchor galaxies and shape cosmic evolution.",
                "HOORAY! Supermassive black holes sit at the heart of galaxies, helping hold millions of stars together!" if is_young else "COSMIC ANCHOR: Supermassive black holes regulate star formation and anchor galactic evolution!" if is_comic else "And so at the center of every grand galaxy, a silent heart beats to guide a billion stars." if is_storybook else "GALACTIC ANCHOR: Supermassive black holes (SMBHs) co-evolve with host galaxies via AGN feedback loops.",
                [
                    DialogueLine(speaker=characters[0].name, text="Every big galaxy like our Milky Way has a supermassive black hole at its center!" if is_young else "Sagittarius A* anchors our Milky Way galaxy with 4.1 million solar masses."),
                    DialogueLine(speaker=characters[1].name, text="Studying black holes teaches us the deepest secrets of our universe!" if is_young else "Gravitational wave astronomy (LIGO/Virgo) opens a new observational window on the universe.")
                ],
                "Spiral galaxy with supermassive black hole core anchoring rotating spiral arms.",
                f"{profile.visual_style} style galaxy black hole core diagram.",
                [characters[0].name, characters[1].name],
                SceneExplanation(
                    what_is_happening="We see that black holes are not cosmic vacuums, but anchors holding galaxies together." if is_young else "Supermassive black holes at galactic centers regulate star formation through active galactic feedback.",
                    concept_learned="Black holes play a vital role in building and shaping galaxies across the cosmos." if is_young else "The M-sigma relation demonstrates co-evolution between supermassive black holes and galactic bulges.",
                    why_it_matters="Without galactic black holes, galaxies like our Milky Way would have evolved very differently." if is_young else "Black holes serve as nature's ultimate laboratories for testing fundamental physical laws.",
                    key_takeaway="Black holes are essential anchors that shape galaxies across the cosmos." if is_young else "Supermassive black holes govern galactic dynamics and co-evolve with the universe."
                )
            )
        ]

        learning_summary = [
            "Black holes form when dying massive stars collapse under extreme gravity.",
            "Mass warps the fabric of 4D spacetime, creating curved gravitational paths.",
            "The event horizon is the point of no return where escape velocity equals the speed of light (r_s = 2GM/c^2).",
            "Swirling accretion disks superheat gas into bright X-ray radiation before crossing the horizon.",
            "Quantum Hawking radiation causes black holes to slowly evaporate over cosmological time scales."
        ]

    else:
        # Generic & Interdisciplinary science topics
        if is_comic:
            title = f"{topic.upper()}: Action Science Issue!"
            summary = f"POW! Dive into the comic adventure exploring the foundational physics, chemical reactions, and engineering principles of {topic}."
        elif is_storybook:
            title = f"The Enchanted Chronicles of {topic.title()}"
            summary = f"Once upon a time, an illustrated tale of wonder revealed the hidden laws and harmonious beauty governing {topic}."
        elif is_cartoon:
            title = f"The Fun Cartoon Guide to {topic.title()}!"
            summary = f"Join our wacky cartoon lab crew on a high-energy animated adventure explaining how {topic} works step by step!"
        else:
            title = f"{topic.title()}: Architectural Specification"
            summary = f"A formal engineering framework mapping the core inputs, internal catalysts, and systemic dynamics of {topic}."

        characters = [
            Character(
                id="char_1",
                name="Sunny Guide" if is_young else "Captain Discovery" if is_comic else "The Storyteller" if is_storybook else "PRIMARY_CORE",
                role="Lead Guide",
                personality="Enthusiastic and sharp",
                appearance="An iconic character with domain instruments",
                clothing="Tailored uniform",
                color_palette=["#F59E0B", "#10B981", "#1E293B"],
                visual_prompt_identity="an iconic character with domain instruments",
                teaching_role="Guides the investigation"
            ),
            Character(
                id="char_2",
                name="Pip Assistant" if is_young else "Gadget Bot" if is_comic else "Gentle Companion" if is_storybook else "AUX_BUS",
                role="Scientific Companion",
                personality="Curious and loyal",
                appearance="A supportive character with measurement gauges",
                clothing="Matching gear",
                color_palette=["#3B82F6", "#6366F1", "#F8FAFC"],
                visual_prompt_identity="a supportive companion character with measurement tools",
                teaching_role="Observes key reactions"
            )
        ]

        learning_objectives = [
            LearningObjective(id="obj_1", concept=f"Foundations of {topic}", description=f"Discover what {topic} is and how it begins." if is_young else f"Define baseline boundary conditions and conservation laws for {topic}.", bloom_level="Remember"),
            LearningObjective(id="obj_2", concept=f"Mechanisms & Interactions", description=f"Watch how parts work together in {topic}." if is_young else f"Examine sub-module coupling and state transitions within {topic}.", bloom_level="Understand"),
            LearningObjective(id="obj_3", concept=f"Cause & Effect in {topic}", description=f"See the magical transformation happen step by step." if is_young else f"Analyze catalytic thresholds and non-linear dynamics in {topic}.", bloom_level="Apply"),
            LearningObjective(id="obj_4", concept=f"Real-World Impact of {topic}", description=f"Discover why {topic} makes our world amazing!" if is_young else f"Synthesize macro-scale applications and technological frontiers of {topic}.", bloom_level="Analyze"),
        ]

        scenes_data = [
            (
                f"Foundations & Input Parameters of {topic}",
                "Core Principles",
                f"Hook the learner with the initial baseline condition of {topic}.",
                f"LOOK OUT! Something exciting is happening with {topic}!" if is_young else f"CRISIS OBSERVED: Baseline parameters of {topic} are unsealed!" if is_comic else f"Once upon a sunlit morning, our journey into {topic} began." if is_storybook else f"SYSTEM INITIALIZATION: Baseline state parameters established for {topic}.",
                [
                    DialogueLine(speaker=characters[0].name, text=f"What are the building blocks of {topic}?" if is_young else f"What are the baseline boundary conditions governing {topic}?"),
                    DialogueLine(speaker=characters[1].name, text="Let's measure the ingredients together!" if is_young else "We begin by measuring input vectors and environmental constraints.")
                ],
                f"Schematic diagram showing the primary input variables and environmental conditions of {topic}.",
                f"{profile.visual_style} style schematic diagram showing input variables of {topic}.",
                [characters[0].name, characters[1].name],
                SceneExplanation(
                    what_is_happening=f"We look at the first ingredients that make {topic} work." if is_young else f"The team maps the initial input variables and baseline conditions for {topic}.",
                    concept_learned=f"Everything in nature starts with simple inputs and rules." if is_young else f"Every physical and technological system in {topic} obeys fundamental conservation and input laws.",
                    why_it_matters="Knowing the start helps us understand the whole story." if is_young else "Understanding the baseline prevents misinterpreting downstream transformations.",
                    key_takeaway=f"Clear inputs start the process of {topic}." if is_young else f"Clear inputs and initial state define the dynamics of {topic}."
                )
            ),
            (
                "Internal Architecture & Component Coupling",
                "Component Mechanics",
                "Identify the key internal actors and pathways involved in the process.",
                "LOOK AT THEM GO! The parts click together and start working like clockwork!" if is_young else f"SUBSYSTEM CLASH: The interlocking components of {topic} engage with high power!" if is_comic else "Like clockwork in a golden music box, each part moved in peaceful harmony." if is_storybook else f"MODULAR COUPLING: Subsystems synchronize across primary operational interfaces.",
                [
                    DialogueLine(speaker=characters[1].name, text="Each part passes energy to the next part!" if is_young else "Notice how each sub-module transfers momentum and state to the next stage."),
                    DialogueLine(speaker=characters[0].name, text="Working together makes the magic happen!" if is_young else "The internal coupling creates the necessary pressure for the reaction!")
                ],
                f"Cutaway architectural schematic detailing the internal mechanics of {topic}.",
                f"{profile.visual_style} style architectural schematic of {topic} internal mechanics.",
                [characters[0].name, characters[1].name],
                SceneExplanation(
                    what_is_happening="The team of parts work together inside the system." if is_young else "Internal modules synchronize to prepare the system for energetic transformation.",
                    concept_learned="Teamwork inside cells and machines makes complex tasks easy." if is_young else "Modular subsystems work in series to facilitate high-efficiency energy and data flow.",
                    why_it_matters="If one part stops, the whole team helps out." if is_young else "Component isolation allows pinpointing where bottlenecks or failures occur.",
                    key_takeaway="Working together enables big transformations." if is_young else "Organized sub-units enable complex systemic capability."
                )
            ),
            (
                "Energy Transfer & Dynamic Flow",
                "Dynamic Flow",
                "Track how energy, momentum, or information flows across boundaries.",
                "WHOOSH! Energy zooms down the tracks to where it is needed most!" if is_young else f"FLOW SURGE: High-energy currents sweep through the pathways of {topic}!" if is_comic else "Like a gentle river of light, energy flowed effortlessly across the land." if is_storybook else f"ENERGY PROPAGATION: Continuous gradient flow across operational conduits.",
                [
                    DialogueLine(speaker=characters[0].name, text="Energy flows like water downhill!" if is_young else "Observe the gradient direction—energy naturally follows the path of least resistance."),
                    DialogueLine(speaker=characters[1].name, text="Everything is moving safely along the path!" if is_young else "Sensors confirm zero leakage along the transmission conduit!")
                ],
                f"Flow diagram illustrating energy and data transmission in {topic}.",
                f"{profile.visual_style} style flow diagram for {topic}.",
                [characters[0].name, characters[1].name],
                SceneExplanation(
                    what_is_happening="Energy travels down paths to power up the system." if is_young else "Energy and information propagate through designated channels to drive the reaction.",
                    concept_learned="Energy naturally moves from high places to low places." if is_young else "Gradients govern the direction and rate of mass and energy transfer.",
                    why_it_matters="Smooth flow keeps systems running without overheating." if is_young else "Efficient transmission prevents wasteful dissipation.",
                    key_takeaway="Gradients move energy where it is needed." if is_young else "Gradients drive purposeful flow across physical systems."
                )
            ),
            (
                "The Core Transformation Catalyst",
                "Catalytic Mechanism",
                "Demonstrate the pivotal reaction, state change, or calculation.",
                "POOF! The special catalyst makes a big sparkle and turns inputs into new treasures!" if is_young else f"KABOOM! The primary catalyst triggers an explosive state change in {topic}!" if is_comic else "With a sparkling chime of magic, energy transformed into living essence." if is_storybook else f"STATE TRANSITION: Primary catalytic threshold reached; enthalpy transfer initiated.",
                [
                    DialogueLine(speaker=characters[0].name, text="The transformation worked! Look at the new creations!" if is_young else "The activation energy has been reached—the transformation is underway!"),
                    DialogueLine(speaker=characters[1].name, text="That special helper made it happen ten times faster!" if is_young else "This catalytic shift is the true engine driving the entire process.")
                ],
                f"Diagrammatic representation of the catalytic reaction and enthalpy state transition in {topic}.",
                f"{profile.visual_style} style diagram of the catalytic reaction and transformation in {topic}.",
                [characters[0].name, characters[1].name],
                SceneExplanation(
                    what_is_happening="A special helper catalyst sparks the big change." if is_young else "The catalyst lowers activation energy and triggers the primary state transformation.",
                    concept_learned="Catalysts speed up reactions without getting used up." if is_young else "Energy and information are converted into new functional states under thermodynamic laws.",
                    why_it_matters="Without catalysts, many life-saving reactions would be too slow." if is_young else "Catalytic transformation is the central value-generating step of the system.",
                    key_takeaway="Catalysts unlock fast, powerful transformations." if is_young else "Catalysis accelerates transformations that sustain the whole process."
                )
            ),
            (
                "Regulation & Feedback Stabilization",
                "Feedback Loops",
                "Explain how the system balances itself against overloads and runaway states.",
                "PHEW! The safety sensor beeps and keeps everything safe and cozy!" if is_young else f"SHIELD ACTIVATED: Automatic feedback dampeners engage to stabilize {topic}!" if is_comic else "A gentle guardian balance ensured the spark never burned too hot or too cold." if is_storybook else f"NEGATIVE FEEDBACK: Homeostatic stabilization loop regulates output amplitude.",
                [
                    DialogueLine(speaker=characters[1].name, text="When it gets too full, the sensor tells the faucet to slow down!" if is_young else "Negative feedback monitors output levels and throttles intake accordingly."),
                    DialogueLine(speaker=characters[0].name, text="That keeps everything balanced and working happily!" if is_young else "This ensures long-term operational resilience under fluctuating conditions.")
                ],
                f"Cybernetic feedback loop diagram illustrating self-regulation in {topic}.",
                f"{profile.visual_style} style feedback control diagram for {topic}.",
                [characters[0].name, characters[1].name],
                SceneExplanation(
                    what_is_happening="A sensor makes sure the system doesn't get overloaded." if is_young else "Feedback mechanisms detect changes and adjust operating parameters to maintain stability.",
                    concept_learned="Balance keeps machines and living bodies healthy." if is_young else "Homeostasis and feedback control prevent catastrophic runaway states.",
                    why_it_matters="Our bodies use feedback to stay warm and machines use it to stay safe." if is_young else "Self-correcting feedback is essential for biological life and robust engineering.",
                    key_takeaway="Feedback keeps systems balanced and safe." if is_young else "Feedback loops maintain balance and protect systems from instability."
                )
            ),
            (
                "Macro-Scale Systemic Impact",
                "Universal Impact",
                "Synthesize why this concept matters across science, technology, and nature.",
                "HOORAY! We solved the puzzle and helped our whole world understand science!" if is_young else f"VICTORY ACCOMPLISHED: The power of {topic} protects and empowers our entire world!" if is_comic else f"And so the land rejoiced, forever blessed by the gentle wisdom of {topic}." if is_storybook else f"SYSTEMIC EQUILIBRIUM: Output validation complete; integrated into broader environment.",
                [
                    DialogueLine(speaker=characters[0].name, text=f"Now we see how {topic} helps animals, plants, and people!" if is_young else f"Now we see how {topic} connects from microscopic reactions to global systems!"),
                    DialogueLine(speaker=characters[1].name, text="Keep asking questions and exploring our amazing universe!" if is_young else "Mastering these mechanisms unlocks our ability to innovate and understand the world.")
                ],
                f"Macro-scale systems overview diagram connecting {topic} to broader scientific domains.",
                f"{profile.visual_style} style macro-scale systems overview diagram for {topic}.",
                [characters[0].name, characters[1].name],
                SceneExplanation(
                    what_is_happening="We see how this idea helps people everywhere in real life." if is_young else "The team examines the broad-scale implications of the process.",
                    concept_learned=f"Understanding {topic} helps us build better tools and protect nature." if is_young else "Fundamental mechanisms scale up to govern global planetary and technological systems.",
                    why_it_matters="Curious minds use science to solve big problems." if is_young else "Deep domain knowledge drives real-world engineering, medicine, and scientific progress.",
                    key_takeaway=f"Learning {topic} shows us how the world works." if is_young else f"Understanding {topic} illuminates how our universe operates at every scale."
                )
            )
        ]

        learning_summary = [
            f"{topic} operates on clear physical inputs, boundary conditions, and conservation laws.",
            "Internal modular subsystems coordinate sequentially to transfer energy and information.",
            "A core catalytic threshold drives the primary functional transformation.",
            "Feedback regulation maintains system equilibrium against external fluctuations.",
            f"Mastering {topic} connects fundamental science to real-world technological solutions."
        ]

    target_count = max(4, min(10, profile.scenes_count))
    selected_scenes_raw = list(scenes_data)
    
    # If more scenes are requested than available in base template, dynamically generate extra granular stages
    extra_stage_templates = [
        (
            f"Analytical Measurement & Precision Analysis of {topic}",
            "Quantitative Analysis",
            "Examine precise data metrics, sensor feedback, and operational tolerances.",
            f"CHECK THE GAUGES! The numbers confirm optimal performance across all test vectors of {topic}!" if is_young else f"DATA VERIFICATION: Real-time telemetry confirms stable state parameters across all channels.",
            [
                DialogueLine(speaker=characters[0].name, text="The telemetry matches our predictive models perfectly!"),
                DialogueLine(speaker=characters[1].name, text="Every sensor reads within designated operating margins.")
            ],
            f"High-tech instrument dashboard displaying real-time metrics for {topic}.",
            f"{profile.visual_style} style technical telemetry dashboard for {topic}.",
            [characters[0].name, characters[1].name],
            SceneExplanation(
                what_is_happening="Instruments measure and verify the precision of the process.",
                concept_learned="Empirical verification and measurement validate scientific theories.",
                why_it_matters="Accurate measurement allows engineers and scientists to refine performance.",
                key_takeaway="Empirical metrics confirm stability and precision."
            )
        ),
        (
            f"Real-World Engineering & Scalability of {topic}",
            "Engineering Applications",
            "Demonstrate how the core principles scale into industrial or technological architectures.",
            f"LOOK HOW BIG IT CAN GROW! Scaled architectures apply {topic} to solve massive global challenges!" if is_young else f"INDUSTRIAL SCALE: System architecture deploys across distributed infrastructure.",
            [
                DialogueLine(speaker=characters[1].name, text="Scaling up requires modular isolation to maintain efficiency!"),
                DialogueLine(speaker=characters[0].name, text="The underlying physics remain invariant across all scales.")
            ],
            f"Architectural blueprint showing distributed scaling of {topic}.",
            f"{profile.visual_style} style architectural blueprint showing scaling of {topic}.",
            [characters[0].name, characters[1].name],
            SceneExplanation(
                what_is_happening="The fundamental principles are scaled up for practical production systems.",
                concept_learned="Fundamental physics and computational models remain invariant under scaling.",
                why_it_matters="Scalability transforms laboratory discoveries into impactful societal technology.",
                key_takeaway="Scalable design brings core concepts into real-world reality."
            )
        ),
        (
            f"Future Innovations & Frontiers in {topic}",
            "Technological Frontiers",
            "Explore cutting-edge research frontiers and emerging breakthroughs.",
            f"TO THE FUTURE! Next-generation breakthroughs will unlock even more potential in {topic}!" if is_young else f"FRONTIER HORIZONS: Next-gen research pushes the theoretical boundaries of the domain.",
            [
                DialogueLine(speaker=characters[0].name, text="Next-generation research promises ten times greater efficiency!"),
                DialogueLine(speaker=characters[1].name, text="The journey of discovery continues into uncharted territories.")
            ],
            f"Futuristic concept rendering showing emerging breakthroughs in {topic}.",
            f"{profile.visual_style} style futuristic laboratory exploring new frontiers in {topic}.",
            [characters[0].name, characters[1].name],
            SceneExplanation(
                what_is_happening="Researchers explore the next frontier of breakthroughs and discoveries.",
                concept_learned="Active scientific research constantly expands our understanding of fundamental laws.",
                why_it_matters="Curiosity and exploration drive continuous human advancement.",
                key_takeaway="Continuous research expands the horizons of what is possible."
            )
        ),
        (
            f"Mastery & Unified Synthesis of {topic}",
            "Comprehensive Synthesis",
            "Synthesize all foundational layers into a complete holistic worldview.",
            f"WE DID IT! We have mastered all foundational principles of {topic}!" if is_young else f"HOLISTIC SYNTHESIS: All analytical layers converge into unified domain mastery.",
            [
                DialogueLine(speaker=characters[0].name, text="Every component, reaction, and feedback loop connects seamlessly!"),
                DialogueLine(speaker=characters[1].name, text="You now possess the foundational knowledge to build and innovate.")
            ],
            f"Comprehensive holistic infographic diagram synthesizing all mechanisms of {topic}.",
            f"{profile.visual_style} style unified synthesis infographic for {topic}.",
            [characters[0].name, characters[1].name],
            SceneExplanation(
                what_is_happening="All individual concepts come together into one complete, coherent picture.",
                concept_learned="True mastery comes from understanding how all sub-mechanisms interact holistically.",
                why_it_matters="Holistic thinking empowers learners to solve complex real-world problems.",
                key_takeaway="Deep understanding unites disparate concepts into cohesive mastery."
            )
        )
    ]

    while len(selected_scenes_raw) < target_count and extra_stage_templates:
        selected_scenes_raw.append(extra_stage_templates.pop(0))
        
    selected_scenes_raw = selected_scenes_raw[:target_count]

    scenes: List[Scene] = []
    for i, data in enumerate(selected_scenes_raw):
        s_title, s_concept, s_purpose, s_narration, s_dialogue, s_vis_desc, s_img_prompt, s_chars, s_expl = data
        scenes.append(
            Scene(
                scene_number=i + 1,
                title=s_title,
                learning_concept=s_concept,
                purpose=s_purpose,
                narration=s_narration,
                dialogue=s_dialogue,
                visual_description=s_vis_desc,
                image_prompt=s_img_prompt,
                characters_present=s_chars,
                explanation=s_expl,
                image_status="pending",
                audio_status="pending"
            )
        )

    return Story(
        id=story_id,
        title=title,
        topic=topic,
        learner_profile=profile,
        summary=summary,
        learning_objectives=learning_objectives,
        characters=characters,
        scenes=scenes,
        learning_summary=learning_summary,
        status=GenerationStatus(
            stage="queued",
            progress_percent=0,
            current_step_label="Story created in queue",
            completed_steps=[]
        ),
        created_at=now,
        updated_at=now
    )


def get_mock_quiz(story: Story) -> Quiz:
    """Generates an aligned 4-question quiz based on the story's domain and learning objectives."""
    topic = story.topic
    cat = get_topic_category(topic)
    is_young = "6" in story.learner_profile.age_group or "9" in story.learner_profile.age_group

    if cat == "biology":
        q1 = QuizQuestion(
            id="q1",
            type="multiple_choice",
            question="What is the primary role of sunlight in photosynthesis?" if is_young else "What photochemical event occurs when 680nm photons hit Photosystem II?",
            options=[
                "To provide energy that splits water and starts making plant food" if is_young else "Resonance excitation of P680 reaction centers driving primary electron transfer",
                "To freeze the leaf so water stays inside",
                "To turn all green leaves purple instantly",
                "To push carbon dioxide out of the planet"
            ],
            correct_answer_index=0,
            explanation="Sunlight provides the initial photon energy to excite electrons and split water molecules." if is_young else "Photons excite P680 reaction centers, transferring electrons to plastoquinone to initiate the Z-scheme.",
            concept_tested="Photon Energy & Light Absorption"
        )
        q2 = QuizQuestion(
            id="q2",
            type="true_false",
            question="True or False: When plants split water molecules during photolysis, they release fresh oxygen into the air." if is_young else "True or False: Photolysis of water (2H2O -> 4H+ + 4e- + O2) serves as the primary source of atmospheric oxygen.",
            options=["True", "False"],
            correct_answer_index=0,
            explanation="True! The oxygen gas we breathe is released as a by-product when plants split water." if is_young else "True! Enzymatic photolysis via the oxygen-evolving complex generates molecular oxygen O2 as a by-product.",
            concept_tested="Water Photolysis & Oxygen Release"
        )
        q3 = QuizQuestion(
            id="q3",
            type="multiple_choice",
            question="How does ATP Synthase create energy battery packs for the plant?" if is_young else "Which electrochemical mechanism drives ATP synthesis across the thylakoid membrane?",
            options=[
                "By spinning like a tiny water turbine as hydrogen helpers rush through" if is_young else "Proton chemiosmotic flow through the F0 domain driving rotational catalysis in F1",
                "By burning tiny pieces of wood inside the leaf",
                "By absorbing sound waves from singing birds",
                "By keeping the leaf completely dark all day"
            ],
            correct_answer_index=0,
            explanation="ATP Synthase spins like a tiny molecular motor powered by hydrogen ions." if is_young else "The proton motive force created by the ETC drives rotary catalytic phosphorylation of ADP into ATP.",
            concept_tested="ATP Synthase Chemiosmosis"
        )
        q4 = QuizQuestion(
            id="q4",
            type="multiple_choice",
            question="What sweet food molecule is created at the end of the Calvin Cycle?" if is_young else "What organic molecule is synthesized from fixed carbon dioxide in the Calvin Cycle?",
            options=[
                "Glucose sugar (food for the plant to grow)" if is_young else "Glucose (C6H12O6) hexose carbohydrate",
                "Salt water crystals",
                "Iron metal sheets",
                "Liquid nitrogen"
            ],
            correct_answer_index=0,
            explanation="The Calvin Cycle combines carbon dioxide and energy to synthesize glucose sugar." if is_young else "RuBisCO fixes CO2, and subsequent reduction steps yield glyceraldehyde-3-phosphate (G3P) and glucose.",
            concept_tested="Calvin Cycle Carbon Fixation"
        )

    elif cat == "ai_tech":
        q1 = QuizQuestion(
            id="q1",
            type="multiple_choice",
            question="How do computer brains (neural networks) look at pictures?" if is_young else "How are input images represented mathematically for neural network ingestion?",
            options=[
                "As grids of pixel numbers fed into input nodes" if is_young else "As high-dimensional input vectors and multi-channel pixel tensors",
                "By printing them on physical paper inside the computer",
                "By converting all colors into sound waves",
                "By guessing without looking at the numbers"
            ],
            correct_answer_index=0,
            explanation="Computers process images by converting pixels into numeric input values." if is_young else "Images are normalized into numerical matrices and vectors before forward propagation.",
            concept_tested="Input Vectors & Representation"
        )
        q2 = QuizQuestion(
            id="q2",
            type="true_false",
            question="True or False: The ReLU activation function turns a neuron ON when the incoming score is positive." if is_young else "True or False: The ReLU activation f(x) = max(0,x) introduces non-linearity without causing vanishing gradients for positive inputs.",
            options=["True", "False"],
            correct_answer_index=0,
            explanation="True! ReLU (max(0, x)) passes positive numbers through and sets negative numbers to zero." if is_young else "True! The derivative of ReLU is 1 for x > 0, which preserves gradient magnitude during backpropagation.",
            concept_tested="ReLU Activation Function"
        )
        q3 = QuizQuestion(
            id="q3",
            type="multiple_choice",
            question="How does backpropagation help the neural network get smarter?" if is_young else "What calculus principle enables backpropagation to compute weight gradients across deep layers?",
            options=[
                "It walks backwards through the brain, tuning weight dials to reduce mistakes" if is_young else "The multivariate chain rule of calculus computing dL/dw sequentially",
                "It deletes the entire brain and starts over every second",
                "It copies answers from other computers randomly",
                "It increases the error score as high as possible"
            ],
            correct_answer_index=0,
            explanation="Backpropagation calculates errors and adjusts weights using gradient descent." if is_young else "The chain rule allows reverse-mode automatic differentiation to propagate error gradients through all layers.",
            concept_tested="Backpropagation & Chain Rule"
        )
        q4 = QuizQuestion(
            id="q4",
            type="multiple_choice",
            question="What is it called when a trained neural network works accurately on brand new pictures?" if is_young else "What property describes a model performing accurately on unseen test distributions?",
            options=[
                "Generalization" if is_young else "Generalization capability without overfitting",
                "Photocopying",
                "Random Guessing",
                "Data Corruption"
            ],
            correct_answer_index=0,
            explanation="Generalization means the model learned the true underlying pattern rather than just memorizing training data." if is_young else "Generalization allows the learned parameter weights to yield low error on out-of-sample data.",
            concept_tested="Generalization & Convergence"
        )

    elif cat == "physics_space":
        q1 = QuizQuestion(
            id="q1",
            type="multiple_choice",
            question="What happens when a giant star runs out of nuclear fuel?" if is_young else "What astrophysical event triggers black hole formation when core mass exceeds the TOV limit?",
            options=[
                "It collapses inward under its own immense gravity into a black hole" if is_young else "Uncontrolled gravitational core collapse overcoming neutron degeneracy pressure",
                "It instantly turns into a giant ball of ice",
                "It floats out of the galaxy like a balloon",
                "It splits into ten identical suns"
            ],
            correct_answer_index=0,
            explanation="Without outward radiation pressure from fusion, gravity pulls all the stellar mass inward." if is_young else "When degeneracy pressure fails, gravitational collapse concentrates mass inside the Schwarzschild radius.",
            concept_tested="Stellar Core Collapse"
        )
        q2 = QuizQuestion(
            id="q2",
            type="true_false",
            question="True or False: The Event Horizon is the point of no return where not even light can escape." if is_young else "True or False: At the Schwarzschild radius r_s = 2GM/c^2, all future-directed light cones point inward toward the singularity.",
            options=["True", "False"],
            correct_answer_index=0,
            explanation="True! Because the escape velocity at the event horizon equals the speed of light, nothing can escape." if is_young else "True! The event horizon is a null hypersurface where spacetime curvature tips all geodesics inward.",
            concept_tested="Event Horizon & Escape Velocity"
        )
        q3 = QuizQuestion(
            id="q3",
            type="multiple_choice",
            question="Why does gas glowing around a black hole in an accretion disk shine so brightly?" if is_young else "What physical mechanism causes the accretion disk to emit high-energy X-ray radiation?",
            options=[
                "Friction and gravity make the swirling gas super hot and energetic" if is_young else "Viscous dissipation and gravitational potential energy conversion in the relativistic plasma",
                "The black hole has giant electric lightbulbs attached to it",
                "It reflects green lasers from alien spaceships",
                "It is made of frozen mirrors"
            ],
            correct_answer_index=0,
            explanation="Swirling gas accelerates to near light speed, rubbing together and reaching millions of degrees." if is_young else "Differential rotation and magnetorotational instability create intense viscous heating emitting X-rays.",
            concept_tested="Accretion Disk Physics"
        )
        q4 = QuizQuestion(
            id="q4",
            type="multiple_choice",
            question="How do black holes slowly lose energy over trillions of years?" if is_young else "Which quantum thermodynamic phenomenon causes black hole mass evaporation?",
            options=[
                "Through tiny quantum particles escaping as Hawking radiation" if is_young else "Hawking radiation from quantum vacuum fluctuations near the horizon",
                "By leaking water into deep space",
                "By turning into clouds of steam immediately",
                "Black holes never lose any energy under any circumstances"
            ],
            correct_answer_index=0,
            explanation="Quantum particle pairs near the horizon allow one particle to escape, slowly draining mass." if is_young else "Virtual particle-antiparticle pairs separated at the horizon result in thermal blackbody radiation emission.",
            concept_tested="Hawking Radiation & Thermodynamics"
        )

    elif cat == "algorithms":
        q1 = QuizQuestion(
            id="q1",
            type="multiple_choice",
            question="What is the role of the Pivot element in QuickSort?" if is_young else "What is the primary function of pivot selection in Lomuto/Hoare partitioning?",
            options=[
                "To serve as the reference benchmark dividing numbers into smaller and larger groups" if is_young else "To establish the boundary element partitioning arrays into <= Pivot and > Pivot subsets",
                "To delete half of the numbers permanently",
                "To reverse the entire array backwards without comparing",
                "To stop the program immediately"
            ],
            correct_answer_index=0,
            explanation="The pivot value splits the array into two subsets: smaller elements to the left, larger to the right." if is_young else "Pivot comparison partitions elements in-place in linear O(n) time.",
            concept_tested="Pivot Selection & Partitioning"
        )
        q2 = QuizQuestion(
            id="q2",
            type="true_false",
            question="True or False: QuickSort sorts numbers in-place without needing large extra memory arrays." if is_young else "True or False: QuickSort operates in-place with O(log n) auxiliary stack space for recursive call frames.",
            options=["True", "False"],
            correct_answer_index=0,
            explanation="True! QuickSort swaps elements directly inside the original array." if is_young else "True! In-place swapping requires no auxiliary array allocations, only logarithmic call stack frames.",
            concept_tested="In-Place Memory Space"
        )
        q3 = QuizQuestion(
            id="q3",
            type="multiple_choice",
            question="What is the average time complexity of QuickSort?" if is_young else "What is the asymptotic average-case time complexity of QuickSort?",
            options=[
                "O(n log n)" if is_young else "O(n log n) average time complexity",
                "O(n^3) cubic time",
                "O(1) constant time",
                "O(n!) factorial time"
            ],
            correct_answer_index=0,
            explanation="QuickSort divides the problem across log2(n) levels, doing O(n) work per level, giving O(n log n)." if is_young else "The recurrence relation T(n) = 2T(n/2) + O(n) resolves to O(n log n) via the Master Theorem.",
            concept_tested="Computational Complexity"
        )
        q4 = QuizQuestion(
            id="q4",
            type="multiple_choice",
            question="When does QuickSort stop dividing smaller sub-arrays (Base Case)?" if is_young else "What base case condition terminates recursive division in QuickSort?",
            options=[
                "When a sub-array has only 1 or 0 numbers left" if is_young else "When subarray length is <= 1 (low >= high)",
                "When the computer runs out of battery",
                "After exactly 1,000,000 steps always",
                "When all numbers turn into zeros"
            ],
            correct_answer_index=0,
            explanation="Arrays of size 1 or 0 are already sorted, so recursion terminates." if is_young else "Subarrays with <= 1 elements are trivially ordered and return in O(1) time.",
            concept_tested="Base Case Termination"
        )

    else:
        q1 = QuizQuestion(
            id="q1",
            type="multiple_choice",
            question=f"What is the foundational starting point for {story.title}?",
            options=[
                "Initial input conditions and basic conservation principles",
                "Total randomness with no physical rules",
                "Stopping all work before beginning",
                "Deleting all components"
            ],
            correct_answer_index=0,
            explanation=f"Every process in {story.topic} begins with clear baseline inputs and boundary conditions.",
            concept_tested="Foundations"
        )
        q2 = QuizQuestion(
            id="q2",
            type="true_false",
            question=f"True or False: Feedback loops in {story.topic} help regulate the system and prevent runaway failure.",
            options=["True", "False"],
            correct_answer_index=0,
            explanation="True! Negative feedback monitors outputs and stabilizes operational rates.",
            concept_tested="System Regulation"
        )
        q3 = QuizQuestion(
            id="q3",
            type="multiple_choice",
            question="What is the role of a catalyst in a transformation?",
            options=[
                "To lower activation energy and accelerate the reaction without being consumed",
                "To destroy all energy in the system",
                "To freeze the system permanently",
                "To prevent any output from forming"
            ],
            correct_answer_index=0,
            explanation="Catalysts speed up reactions by providing lower-energy reaction pathways.",
            concept_tested="Catalytic Mechanism"
        )
        q4 = QuizQuestion(
            id="q4",
            type="multiple_choice",
            question=f"Why is studying {story.topic} valuable in the real world?",
            options=[
                "It enables technological innovation, medical advances, and deeper understanding of nature",
                "It has no connection to real life",
                "It only works in video games",
                "It prevents anyone from inventing new tools"
            ],
            correct_answer_index=0,
            explanation=f"Mastering the mechanisms behind {story.topic} drives scientific progress and practical engineering.",
            concept_tested="Real-World Impact"
        )

    return Quiz(
        story_id=story.id,
        story_title=story.title,
        questions=[q1, q2, q3, q4]
    )

