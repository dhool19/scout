# ScoutAI Chrome Extension

## Backend Setup

### 1. Navigate to Backend Folder

```bash
cd scout-backend
```

### 2. Create Virtual Environment

```bash
python -m venv venv
```

### 3. Activate Virtual Environment

#### Windows

```bash
venv\Scripts\activate
```

#### Mac/Linux

```bash
source venv/bin/activate
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

### 5. Configure Environment Variables

Create a `.env` file inside the `scout-backend` directory and add:

```env
OPENAI_API_KEY=your_openai_api_key
```

### 6. Run Backend Server

```bash
uvicorn main:app --reload
```

Backend will run at:

```bash
http://127.0.0.1:8000
```

---

# Frontend Setup

### 1. Navigate to Frontend Folder

```bash
cd scout-frontend
```

### 2. Install Dependencies

```bash
npm install
```

### 3. Build Chrome Extension

```bash
npm run build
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
