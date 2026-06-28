# Elvan

A full-stack e-commerce application starter built with:
- Frontend: React (JavaScript)
- Backend: Python (FastAPI)
- Database: PostgreSQL

## Project structure
- frontend/ - React app
- backend/ - Python API
- docker-compose.yml - PostgreSQL service

## Getting started

### 1. Backend
```bash
cd backend
.\.venv\Scripts\activate
python -m pip install -r requirements.txt
python -m uvicorn app.main:app --reload --port 8000
```

### 2. Seed data
```bash
cd backend
.\.venv\Scripts\activate
python seed.py
```

### 3. Frontend
```bash
cd frontend
npm install
npm run dev
```

### 4. Database
```bash
docker compose up -d
```

## API endpoints
- `GET /health` - backend health
- `GET /products` - list products

## Notes
- Configure `backend/.env` to customize database and secret settings.
- Frontend uses `VITE_API_BASE` for API base URL if needed.
