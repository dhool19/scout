# Scout

## Overview

Scout is a browser-native AI assistant designed to transform unstructured web content into contextual intelligence. The platform combines a lightweight Chrome extension frontend with a scalable FastAPI backend to enable real-time webpage analysis using large language models. Scout captures webpage context directly from the active browser session, processes the extracted content through an AI orchestration layer, and returns structured insights directly inside the browser experience.

---

# Core Capabilities

* Real-time webpage content extraction
* AI-powered summarization and contextual analysis
* Browser-native interaction workflow
* OpenAI API integration
* Low-latency frontend/backend communication
* Extensible prompt engineering pipeline

---

## Project Setup
1. Navigate to backend `scout-backend/` and create and activate a Python virtual environment.

2. Install dependencies:

```bash
pip install -r requirements.txt
```

3. Copy `.env.example` to `.env` in the backend directory and add your OpenAI API key to it.

### Run the backend

From `scout-backend/`, run:

```bash
uvicorn main:app --reload
```

---

# Run the frontend

1. Navigate to `scout-frontend/` directory and install dependencies:

```bash
npm install
```

2. Copy `.env.example` to `.env` in the frontend directory.

3. Build Chrome extension

```bash
npm run build
```

---

# Load Chrome Extension

1. Open Google Chrome. Go to:

```bash
chrome://extensions
```

2. Enable **Developer Mode**
3. Click **Load unpacked**
4. Select:

```bash
scout-frontend/build
```

The ScoutAI extension should now appear in Chrome.

# Docker Setup

1. Build Backend Docker Image

Run the following command inside the `scout-backend/` directory:

```bash
docker build -t scout-backend .
```

2. Run Docker Container

```bash
docker run \
  --name scout \
  -p 8000:8000 \
  --env-file .env \
  scout-backend
```

## Preview

### Summarization

<img src="./assets/summarize.jpg" width="100%" alt="Scout AI Summarization Preview" />

---

### Key Points Extraction

<img src="./assets/key-points.jpg" width="100%" alt="Scout AI Key Points Preview" />

---

### Flashcards Generation

<img src="./assets/flashcards.jpg" width="100%" alt="Scout AI Flashcards Preview" />
