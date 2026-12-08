"""HTTP layer. Run: uvicorn jobfeed.api:app --reload"""
from pathlib import Path
from typing import Optional

from fastapi import FastAPI

from jobfeed.feed import load, search

DATA_PATH = Path(__file__).resolve().parent.parent / "data" / "jobs.json"
JOBS = load(DATA_PATH)

app = FastAPI(title="Fresher Job Feed")


@app.get("/jobs")
def list_jobs(city: Optional[str] = None, q: Optional[str] = None, fresher_only: bool = True):
    """GET /jobs?city=Pune&q=analyst -> JSON list, newest first."""
    return search(JOBS, city=city, role_contains=q, fresher_only=fresher_only)


@app.get("/health")
def health():
    return {"status": "ok", "jobs_loaded": len(JOBS)}
