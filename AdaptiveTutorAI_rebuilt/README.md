# AdaptiveTutor AI

Phase-1 adaptive programming tutor with:

- Fixed curriculum hierarchy
- Deterministic adaptive rule engine
- Question history and duplicate prevention
- AI-inferred confidence tracking
- Weak-topic detection and recommendations
- FastAPI backend with optional Ollama + Gemma content generation
- React + Vite + Tailwind frontend

## Run backend

```bash
cd backend
pip install -r requirements.txt
python main.py
```

## Run frontend

```bash
cd frontend
npm install
npm run dev
```

## API base URL

The frontend expects the backend at:

```bash
http://localhost:8000/api
```

Set `VITE_API_BASE_URL` if needed.
