# Prototype - Real-time Pair-Programming (Backend)

See top-level README for details. This backend is compatible with the included frontend.
Start backend:
```
cd backend
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
export DATABASE_URL="sqlite:///./dev.db"
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```
