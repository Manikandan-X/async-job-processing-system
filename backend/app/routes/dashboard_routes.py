from fastapi import APIRouter, Depends, Query, Request
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.core.rate_limiter import limiter
from app.schemas.dashboard import (
    DashboardSummaryResponse,
    QueueStatsResponse,
    RecentJobItem,
)
from app.services.dashboard_service import DashboardService


router = APIRouter(prefix="/dashboard", tags=["Dashboard"])
dashboard_service = DashboardService()


@router.get("/summary", response_model=DashboardSummaryResponse)
@limiter.limit("30/minute")
def get_dashboard_summary(
    request: Request,
    db: Session = Depends(get_db),
):
    return dashboard_service.get_summary(db=db)


@router.get("/queue-stats", response_model=QueueStatsResponse)
@limiter.limit("30/minute")
def get_queue_stats(
    request: Request,
    db: Session = Depends(get_db),
):
    return dashboard_service.get_queue_stats(db=db)


@router.get("/recent-jobs", response_model=list[RecentJobItem])
@limiter.limit("20/minute")
def get_recent_jobs(
    request: Request,
    limit: int = Query(default=10, ge=1, le=100),
    db: Session = Depends(get_db),
):
    return dashboard_service.get_recent_jobs(db=db, limit=limit)