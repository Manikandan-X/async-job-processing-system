from fastapi import APIRouter, Depends, HTTPException, Request
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.core.rate_limiter import limiter
from app.schemas.retry_log import RetryLogResponse
from app.services.retry_log_service import RetryLogService


router = APIRouter(
    prefix="/jobs",
    tags=["Retry Logs"],
)

retry_log_service = RetryLogService()


@router.get("/{job_id}/retry-logs", response_model=list[RetryLogResponse])
@limiter.limit("20/minute")
def get_retry_logs(
    request: Request,
    job_id: int,
    db: Session = Depends(get_db),
):
    logs = retry_log_service.get_retry_logs_for_job(
        db=db,
        job_id=job_id,
    )

    if logs is None:
        raise HTTPException(
            status_code=404,
            detail="Job not found",
        )

    return logs