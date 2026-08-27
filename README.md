# 🎨 AI Storyboard Generator

> **Turn any complex educational concept into an engaging, adaptive, visual story.**

An end-to-end, production-quality AI SaaS platform that transforms difficult topics into visual storyboards with consistent characters, dynamic visual panels, voiceover narration, cinematic presentation modes, deep-dive scene explanations, interactive concept checkpoints, and publication-ready PDF exports.

---

## ✨ Key Features

- 🧠 **Adaptive Pedagogical Synthesis**: Dynamically adapts scientific vocabulary, analogies, and complexity based on target audience (`Ages 6–8`, `Ages 9–12`, `Ages 13–15`, `Ages 16–18`, `College`, `Adult`) and difficulty level (`Beginner`, `Intermediate`, `Advanced`).
- 🎨 **4 Exclusive Visual Illustration & Narrative Engines**:
  1. 💥 **Educational Comic**: Graphic novel panel layout with speech bubbles, high-contrast captions, halftone textures, and SFX stickers (`💥 BOOM!`, `⚡ ZAP!`).
  2. 🎬 **2D Cartoon Explainer** (*Kurzgesagt / TED-Ed style*): Vibrant classroom/lab stage with character mascots, glowing wands, and step sequence tags (`★ SCENE 1 ★`).
  3. 📖 **Illuminated Storybook**: Royal starry night aesthetic with golden filigree chapter banners, celestial lanterns, and parchment scrolls.
  4. 📐 **Minimal Technical Illustration**: High-precision Obsidian CAD blueprints with coordinate grids, formal mathematical equations, and pulsing data signal buses.
- 🔬 **Topic-Accurate Pedagogical Visualizations**:
  - **Algorithms (e.g. QuickSort)**: Step 1 Pivot selection with reticle $\rightarrow$ Step 2 Two-way linear partitioning ($O(n)$) $\rightarrow$ Step 3 Binary recursion tree $\rightarrow$ Step 4 In-place sorted array with $O(n \log n)$ bounds.
  - **Biology (e.g. Photosynthesis)**: Leaf cutaway photon influx ($680\text{nm}$) $\rightarrow$ Photolysis water splitting ($2\text{H}_2\text{O} \rightarrow 4\text{H}^+ + 4e^- + \text{O}_2 \uparrow$) $\rightarrow$ Electron Transport Chain & ATP Synthase turbine $\rightarrow$ Calvin Cycle glucose synthesis ($\text{C}_6\text{H}_{12}\text{O}_6$).
  - **AI & Deep Learning**: Input vector transmission $\rightarrow$ Hidden ReLU activation firing $\rightarrow$ Prediction loss calculation $\rightarrow$ Backpropagation gradient descent.
  - **Physics & Space**: Spacetime curvature $\rightarrow$ Event horizon ($r_s = \frac{2GM}{c^2}$) $\rightarrow$ Relativistic Doppler-beamed accretion disk $\rightarrow$ Quantum Hawking radiation.
- 🎙️ **Voiceover Narration & Multi-Mode Audio Player**:
  - **OpenAI TTS-1**: High-fidelity AI speech synthesis.
  - **Web Speech API Fallback**: Browser-native SpeechSynthesis fallback when API keys are absent.
  - **Text-Only Unavailable Mode**: Graceful non-blocking fallback if neither audio mode is available.
- 🎬 **Cinematic Story Mode**: Fullscreen auto-advancing presentation view with smooth motion and keyboard navigation (`ArrowLeft`, `ArrowRight`, `Esc`).
- 🔍 **"Explain This Scene" Drawer**: 4-part deep-dive breakdown: *What is happening?*, *What concept are you learning?*, *Why does it matter?*, and *Key takeaway*.
- 📝 **"Test Yourself" Interactive Quiz**: 4-question adaptive multiple-choice and true/false assessment aligned to Bloom's Taxonomy with instant feedback, scoring, and confetti celebrations.
- 📄 **Publication-Quality PDF Export**: Downloadable multi-page educational comic PDF generated with ReportLab including story synopsis, Bloom learning objectives, character bibles, and scene panels.
- 💾 **Persistent Story History**: Saved stories drawer backed by local JSON storage with search, filtering, and instant loading.
- ⚡ **Multi-Provider AI Architecture**: Native support for **Google Gemini API** (`google-genai` with `gemini-2.5-flash`), **OpenAI API** (`gpt-4o-mini`, `dall-e-3`, `tts-1`), and a local pedagogical fallback engine.

---

## 🏗️ Architecture

```mermaid
graph TD
    subgraph Frontend ["Frontend (React + Vite + Tailwind CSS + Lucide)"]
        UI_Home[Landing & Hero Section]
        UI_Create[Creation Studio & Inspiration Chips]
        UI_Progress[9-Stage Generation Monitor]
        UI_Board[Interactive Comic Storyboard]
        UI_Detail[Scene Detail High-Res Modal]
        UI_Player[Story Mode Presentation Cinema]
        UI_Quiz[Interactive Concept Quiz Modal]
        UI_PDF[PDF Export Downloader]
        UI_History[Saved Stories History Drawer]
    end

    subgraph Backend ["Backend (FastAPI + Pydantic + Python 3.12)"]
        API[FastAPI Routers & Static Mounts]
        Pipeline[AI Multi-Stage Story Pipeline]
        LLM[LLM Service - Gemini & OpenAI & Local]
        IMG[Image Service - DALL-E & Dynamic SVG]
        TTS[Narration Service - OpenAI TTS & Web Speech]
        PDF[ReportLab Storyboard PDF Generator]
        Store[Storage Abstraction Service]
        Mock[Pedagogical Visual Engine]
    end

    subgraph Storage ["Persistent Storage (Local / Cloud-Ready)"]
        JSON_DB[(Story Metadata & Scenes JSON)]
        IMG_DIR[(Rendered Scene Artworks)]
        AUDIO_DIR[(Narration Audio Files)]
        EXPORTS_DIR[(Exported PDFs)]
    end

    UI_Create --> API
    API --> Pipeline
    Pipeline --> LLM
    Pipeline --> IMG
    Pipeline --> TTS
    Pipeline --> Store
    API --> PDF
    Store --> JSON_DB
    Store --> IMG_DIR
    Store --> AUDIO_DIR
    Store --> EXPORTS_DIR
    UI_Board --> API
```

---

## 🛠️ Tech Stack

### Backend
- **Python 3.12**
- **FastAPI**: High-performance asynchronous API framework
- **Pydantic v2**: Strict schema validation and structured outputs
- **Google GenAI SDK**: Official `google-genai` integration for Gemini models
- **OpenAI Python SDK**: Structured outputs (`gpt-4o-mini`), DALL-E 3 (`dall-e-3`), and TTS (`tts-1`)
- **ReportLab**: Multi-page PDF generation engine
- **Uvicorn**: ASGI web server
- **Pytest**: Automated test suite

### Frontend
- **React 18 / 19**: Modern component architecture and reactive state
- **Vite**: Ultra-fast build tool and dev server
- **Tailwind CSS**: Custom design system with glassmorphism and theme tokens
- **Lucide React**: Iconography
- **Canvas Confetti**: Visual celebration on quiz completion
- **Oxlint**: High-speed JavaScript/JSX linter

---

## 📁 Project Structure

```
Ai StoryBoard Generator/
├── backend/
│   ├── app/
│   │   ├── services/
│   │   │   ├── image.py       # DALL-E 3 & Styled SVG generator
│   │   │   ├── llm.py         # Gemini & OpenAI structured LLM calls
│   │   │   ├── mock_ai.py     # Local pedagogical story engine
│   │   │   ├── pdf.py         # ReportLab PDF export engine
│   │   │   ├── storage.py     # Local JSON persistence service
│   │   │   └── tts.py         # OpenAI TTS & audio management
│   │   ├── config.py          # Environment settings
│   │   ├── main.py            # FastAPI app & endpoint routing
│   │   ├── models.py          # Pydantic data schemas
│   │   ├── pipeline.py        # 9-stage asynchronous story workflow
│   │   └── prompts.py         # Pedagogical LLM prompts
│   ├── data/                  # Runtime asset directory (Git-ignored)
│   │   ├── audio/
│   │   ├── exports/
│   │   ├── images/
│   │   └── stories/
│   ├── tests/                 # Backend Pytest test suite
│   ├── .env.example           # Template environment configuration
│   ├── pytest.ini             # Pytest configuration
│   ├── requirements.txt       # Python dependencies
│   └── verify_live_stack.py   # End-to-end stack verification script
├── frontend/
│   ├── src/
│   │   ├── components/        # React UI components
│   │   │   ├── AudioPlayer.jsx
│   │   │   ├── Header.jsx
│   │   │   ├── Hero.jsx
│   │   │   ├── QuizModal.jsx
│   │   │   ├── SceneCard.jsx
│   │   │   ├── SceneDetailModal.jsx
│   │   │   ├── Storyboard.jsx
│   │   │   ├── StoryModePlayer.jsx
│   │   │   └── ...
│   │   ├── services/
│   │   │   └── api.js         # Axios API client
│   │   ├── App.jsx            # Main app shell
│   │   ├── index.css          # Core CSS & theme tokens
│   │   └── main.jsx           # React DOM entrypoint
│   ├── package.json           # Frontend dependencies & scripts
│   ├── tailwind.config.js     # Tailwind CSS configuration
│   └── vite.config.js         # Vite configuration
└── README.md
```

---

## 🚀 Setup Instructions for Windows

### 1. Prerequisites
- **Node.js**: v18+ (verified on v20/v22)
- **Python**: 3.10+ (tested on Python 3.12)

---

### 2. Backend Startup

In PowerShell or Command Prompt:

```powershell
cd backend

# 1. Create Python virtual environment
python -m venv venv

# 2. Activate virtual environment
.\venv\Scripts\activate

# 3. Install required Python packages
pip install -r requirements.txt

# 4. Create local environment configuration from example template
copy .env.example .env

# 5. Launch FastAPI application server
.\venv\Scripts\python.exe -m uvicorn app.main:app --host 127.0.0.1 --port 8000 --reload
```

The backend server will run at **`http://127.0.0.1:8000`**.
Interactive Swagger documentation is available at **`http://127.0.0.1:8000/docs`**.

---

### 3. Frontend Startup

In a second terminal:

```powershell
cd frontend

# 1. Install Node.js dependencies
cmd /c npm install

# 2. Start Vite development server
cmd /c npm run dev
```

The application interface will open at **`http://localhost:5173`**.

---

## ⚙️ Environment Variables (`backend/.env`)

```ini
# Google Gemini API Key (Recommended - Supports Gemini 2.5 Flash)
GEMINI_API_KEY=
GEMINI_MODEL=gemini-2.5-flash

# OpenAI API Key (Supports GPT-4o-mini, DALL-E-3, OpenAI TTS)
OPENAI_API_KEY=
OPENAI_TEXT_MODEL=gpt-4o-mini
OPENAI_IMAGE_MODEL=dall-e-3
OPENAI_TTS_MODEL=tts-1
OPENAI_TTS_VOICE=alloy

# Force Mock AI mode even if API key exists (true/false)
USE_MOCK_AI=false

# Server Configuration
PORT=8000
HOST=0.0.0.0
FRONTEND_URL=http://localhost:5173
ENVIRONMENT=development
```

---

## 🔄 Mock & Fallback Modes

The platform features built-in fallback mechanisms for seamless execution regardless of API key availability:

1. **Structured Story LLM Fallback**: If no Gemini or OpenAI API keys are provided in `.env`, the system activates `USE_MOCK_AI=true` using the local pedagogical engine (`mock_ai.py`).
2. **Visual Panel Fallback**: If DALL-E 3 is unavailable, the image service generates styled SVG vector panel illustrations matching the story's visual engine.
3. **Voiceover Audio Fallback**: If OpenAI TTS is unavailable, the backend returns `audio_url = None` without generating empty MP3 files. Frontend `AudioPlayer` uses the browser's Web Speech API (`SpeechSynthesis`) with pitch/rate controls. If Web Speech is unsupported, a non-blocking `"Narration unavailable"` indicator is displayed.

---

## 🧪 Testing Commands

### Run Backend Unit Tests
```powershell
cd backend
.\venv\Scripts\python.exe -m pytest
```

### Run Full Live Stack Verification
```powershell
cd backend
.\venv\Scripts\python.exe verify_live_stack.py
```

### Run Frontend Linter & Production Build
```powershell
cd frontend
cmd /c npm run lint
cmd /c npm run build
```

---

## 🌐 Deployment Information

### Containerization (Docker)
The backend FastAPI service and frontend static bundle can be containerized for deployment on cloud services (AWS ECS, GCP Cloud Run, Railway, Render, or Azure App Service):
- **Backend API**: Expose port `8000`, run `uvicorn app.main:app --host 0.0.0.0 --port 8000`. Ensure persistent volume mount for `/data`.
- **Frontend App**: Build with `npm run build` and serve static `/dist` bundle via Nginx or Cloudflare Pages. Set `VITE_API_BASE_URL` to point to the backend domain.

---

## ⚠️ Limitations

1. **Browser Speech Synthesis**: Web Speech API (`speechSynthesis`) voice quality varies by browser/OS and requires user interaction before autoplaying on mobile devices.
2. **External API Quotas**: When using live OpenAI or Google Gemini API keys, generation rates are subject to provider rate limits.
3. **Local File Persistence**: Stories and generated static assets are stored in `backend/data/`. For multi-instance cloud deployments, configure S3/GCS bucket storage.

---

## 📄 License
MIT License. Built for educational clarity and visual learning.
