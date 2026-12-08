from pathlib import Path

from fastapi import FastAPI

from jobfeed.feed import load, search

JOBS = load(Path(__file__).parent / "data" / "jobs.json")

app = FastAPI(title="JobFeed")

@app.get("/jobs")
def get_jobs(city: str | None = None, q: str | None = None):
    return search(JOBS, city=city, role_contains=q)