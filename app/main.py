from pathlib import Path
from fastapi import Depends, FastAPI, HTTPException, Request
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
from sqlalchemy.orm import Session
from app.db import Base, engine, get_db
from app.models import Job
from app.schemas import JobCreate, JobRead
from app.providers import get_story_provider
from app.config import settings

Base.metadata.create_all(bind=engine)
app = FastAPI(title="Cartoon Video Factory", version="0.1.0")
templates = Jinja2Templates(directory=str(Path(__file__).parent / "templates"))

@app.get("/health")
def health():
    return {"status": "ok", "environment": settings.app_env}

@app.get("/", response_class=HTMLResponse)
def dashboard(request: Request, db: Session = Depends(get_db)):
    jobs = db.query(Job).order_by(Job.created_at.desc()).limit(50).all()
    return templates.TemplateResponse("index.html", {"request": request, "jobs": jobs, "demo_mode": settings.demo_mode})

@app.get("/api/jobs", response_model=list[JobRead])
def list_jobs(db: Session = Depends(get_db)):
    return db.query(Job).order_by(Job.created_at.desc()).limit(100).all()

@app.post("/api/jobs", response_model=JobRead, status_code=201)
def create_job(payload: JobCreate, db: Session = Depends(get_db)):
    job = Job(title=payload.title, concept=payload.concept, status="queued")
    db.add(job)
    db.commit()
    db.refresh(job)
    return job

@app.get("/api/jobs/{job_id}", response_model=JobRead)
def get_job(job_id: int, db: Session = Depends(get_db)):
    job = db.get(Job, job_id)
    if not job:
        raise HTTPException(status_code=404, detail="Job not found")
    return job

@app.post("/api/jobs/{job_id}/run", response_model=JobRead)
def run_demo_job(job_id: int, db: Session = Depends(get_db)):
    job = db.get(Job, job_id)
    if not job:
        raise HTTPException(status_code=404, detail="Job not found")
    if not settings.demo_mode:
        raise HTTPException(status_code=409, detail="Manual run endpoint is demo-only in this milestone")
    if job.status == "completed":
        return job
    job.status = "running"
    db.commit()
    try:
        result = get_story_provider().generate(job.title, job.concept)
        job.script = result.script
        job.provider = result.provider
        job.estimated_cost_inr = result.estimated_cost_inr
        job.status = "completed"
        job.error = ""
    except Exception as exc:
        job.status = "failed"
        job.error = str(exc)[:1000]
        db.commit()
        raise HTTPException(status_code=500, detail="Job execution failed")
    db.commit()
    db.refresh(job)
    return job
