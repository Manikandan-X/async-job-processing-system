from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.schemas.job import JobCreate, JobResponse
from app.services.job_service import JobService
from app.repositories.dead_letter_repository import DeadLetterRepository

from fastapi import Request
from app.core.rate_limiter import limiter


router = APIRouter(prefix="/jobs", tags=["Jobs"])
job_service = JobService()
dead_letter_repository = DeadLetterRepository()

@router.post("/", response_model=JobResponse, status_code=201)
@limiter.limit("5/minute")
def create_job(request: Request, job_data: JobCreate, db: Session = Depends(get_db)):
    return job_service.create_job(db=db, job_data=job_data)


@router.get("/", response_model=list[JobResponse])
@limiter.limit("20/minute")
def get_all_jobs(request: Request, db: Session = Depends(get_db)):
    return job_service.get_all_jobs(db=db)

@router.get("/{job_id}", response_model=JobResponse)
@limiter.limit("30/minute")
def get_job_by_id(request: Request, job_id: int, db: Session = Depends(get_db)):
    return job_service.get_job_by_id(db=db, job_id=job_id)

@router.put("/{job_id}/cancel", response_model=JobResponse)
@limiter.limit("5/minute")
def cancel_job(
    request: Request,
    job_id: int,
    db: Session = Depends(get_db),
):
    return job_service.cancel_job(db, job_id)

