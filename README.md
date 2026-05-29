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

## Backend Setup

1. Navigate to Backend Folder

```bash
cd scout-backend
```

2. Create Virtual Environment

```bash
python -m venv venv
```

3. Activate Virtual Environment

#### Windows

```bash
venv\Scripts\activate
```

#### Mac/Linux

```bash
source venv/bin/activate
```

4. Install Dependencies

```bash
pip install -r requirements.txt
```

5. Configure Environment Variables

Create a `.env` file inside the `scout-backend` directory and add:

```env
OPENAI_API_KEY=your_openai_api_key
```

6. Run Backend Server

```bash
uvicorn main:app --reload
```

Backend will run at:

```bash
http://127.0.0.1:8000
```

---

# Frontend Setup

1. Navigate to Frontend Folder

```bash
cd scout-frontend
```

2. Install Dependencies

```bash
npm install
```

3. Build Chrome Extension

```bash
npm run build
```

4. Configure Environment Variables

Create a `.env` file inside the `scout-frontend` directory and add:

```env
VITE_API_URL=backend_URL
```

---

# Load Chrome Extension

1. Open Google Chrome
2. Go to:

```bash
chrome://extensions
```

3. Enable **Developer Mode**
4. Click **Load unpacked**
5. Select:

```bash
scout-frontend/build
```

The ScoutAI extension should now appear in Chrome.

# Docker Setup

1. Build Backend Docker Image

Run the following command inside the `scout-backend` directory:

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
