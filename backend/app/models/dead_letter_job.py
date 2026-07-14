from datetime import datetime
from typing import Any

from sqlalchemy import DateTime, ForeignKey, JSON, String, Text
from sqlalchemy.orm import Mapped, mapped_column

from app.core.database import Base


class DeadLetterJob(Base):
    __tablename__ = "dead_letter_jobs"

    id: Mapped[int] = mapped_column(primary_key=True)

    original_job_id: Mapped[int] = mapped_column(
        ForeignKey("jobs.id"),
        nullable=False,
    )

    job_type: Mapped[str] = mapped_column(String(100))

    payload: Mapped[dict[str, Any]] = mapped_column(JSON)

    priority: Mapped[str] = mapped_column(String(20))

    failure_reason: Mapped[str] = mapped_column(Text)

    failed_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        default=datetime.now,
    )