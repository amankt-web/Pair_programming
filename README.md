# Pair Programming Prototype - Fullstack (Backend + Frontend)

## Contents
- `backend/` - FastAPI backend (rooms, websocket, autocomplete mock)
- `frontend/` - Vite + React + TypeScript minimal frontend with Redux Toolkit

## How to run (backend)
1. Python 3.10+ recommended.
2. Start backend:
   ```
   cd backend
   python -m venv .venv
   source .venv/bin/activate
   pip install -r requirements.txt
   export DATABASE_URL="sqlite:///./dev.db"
   uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
   ```

## How to run (frontend)
1. Node 18+ / npm 9+ recommended.
2. Start frontend:
   ```
   cd frontend
   npm install
   npm run dev
   ```
   Open the Vite dev URL (usually http://localhost:3000).

## Notes
- The frontend expects backend endpoints at the same host. If the backend runs on a different host or port, set environment variable `VITE_API_BASE` in a `.env` file in the `frontend` folder (for example `VITE_API_BASE=http://localhost:8000`).
- This is a minimal demo using a plain textarea as the editor (no CodeMirror). Sync strategy is last-write-wins.
- Autocomplete is mocked via a simple rule-based endpoint.

## Improvements with more time
- Use CodeMirror or Monaco with collaborative cursors.
- Use CRDT/OT for conflict-free collaboration instead of last-write-wins.
- Add authentication, session handling, and presence indicators.
- Add Dockerfile / docker-compose for easy local deployment.
- Add unit & integration tests.
