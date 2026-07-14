"""add scheduled_for to jobs table

Revision ID: d6c4fe6452ee
Revises: 8726860088df
Create Date: 2026-07-13 16:00:26.975356

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = 'd6c4fe6452ee'
down_revision: Union[str, Sequence[str], None] = '8726860088df'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.add_column(
        "jobs",
        sa.Column("scheduled_for", sa.DateTime(timezone=True), nullable=True),
    )


def downgrade() -> None:
    op.drop_column("jobs", "scheduled_for")
