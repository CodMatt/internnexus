# internnexus

Internship aggregator for Singapore students.

## Stack
- Frontend: Next.js
- Backend: FastAPI
- Database: PostgreSQL (via Docker)

## Quick Start (Dev)

1) Start Postgres (from repo root)
```bash
docker compose up -d
```

2) Backend
```bash
cd backend
python -m venv .venv
. .venv/Scripts/activate
pip install -r requirements.txt

# set env
copy .env.example .env

uvicorn app.main:app --reload
```

3) Frontend
```bash
cd frontend
copy .env.example .env.local
npm install
npm run dev
```

## Manual ingest
Place CSV/JSON files in `backend/data` and run:
```bash
cd backend
python -m app.ingest --file data/sample.csv
```

## Scrape Indeed SG (local)
This uses public search pages. Respect robots.txt and keep rate limits gentle.
```bash
cd backend
python -m app.scrape --query "intern" --location "Singapore" --pages 2
```

If you hit HTTP 403, Indeed is blocking automated traffic. You can try:
- Reducing pages and adding longer delays.
- Setting `INDEED_USER_AGENT` and `INDEED_COOKIE` in your environment.
