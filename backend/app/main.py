from fastapi import FastAPI, Query
from fastapi.middleware.cors import CORSMiddleware
from typing import List

from .db import Base, engine, get_db
from .schemas import InternshipRead
from .crud import search_internships, latest_internships, purge_old_internships

app = FastAPI(title="internnexus API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.on_event("startup")
def on_startup():
    Base.metadata.create_all(bind=engine)
    with get_db() as db:
        purge_old_internships(db)


@app.get("/health")
def health():
    return {"status": "ok"}


@app.get("/internships", response_model=List[InternshipRead])
def list_internships(
    q: str | None = None,
    location: str | None = None,
    category: str | None = None,
    major: str | None = None,
    stipend_type: str | None = None,
    sort: str = Query("newest", pattern="^(newest|oldest)$"),
    limit: int = Query(50, ge=1, le=200),
    offset: int = Query(0, ge=0),
):
    with get_db() as db:
        return search_internships(
            db,
            q=q,
            location=location,
            category=category,
            major=major,
            stipend_type=stipend_type,
            sort=sort,
            limit=limit,
            offset=offset,
        )


@app.get("/internships/latest", response_model=List[InternshipRead])
def list_latest_internships(
    days: int = Query(7, ge=1, le=30),
    limit: int = Query(50, ge=1, le=200),
):
    with get_db() as db:
        return latest_internships(db, days=days, limit=limit)
