## Frontend (Vite + React + TypeScript)
Install and run:
```
cd frontend
npm install
npm run dev
```
The frontend assumes backend API is served from same host (so WebSocket path `/ws/{room}` and REST `/rooms` and `/autocomplete`).
If backend is on a different host, set VITE_API_BASE in `.env` (e.g. VITE_API_BASE=http://localhost:8000)
