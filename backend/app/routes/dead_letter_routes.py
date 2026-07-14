from fastapi import APIRouter, Depends, Request
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.core.rate_limiter import limiter
from app.repositories.dead_letter_repository import DeadLetterRepository

router = APIRouter(
    prefix="/dead-letter-jobs",
    tags=["Dead Letter Queue"],
)

dead_letter_repository = DeadLetterRepository()


@router.get("/")
@limiter.limit("20/minute")
def get_dead_letter_jobs(
    request: Request,
    db: Session = Depends(get_db),
):
    return dead_letter_repository.get_all(db)