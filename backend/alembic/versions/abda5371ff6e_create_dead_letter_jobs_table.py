"""create dead_letter_jobs table

Revision ID: abda5371ff6e
Revises: d6c4fe6452ee
Create Date: 2026-07-13 17:31:39.389996

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = 'abda5371ff6e'
down_revision: Union[str, Sequence[str], None] = 'd6c4fe6452ee'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.create_table(
        "dead_letter_jobs",
        sa.Column("id", sa.Integer(), primary_key=True),
        sa.Column("original_job_id", sa.Integer(), nullable=False),
        sa.Column("job_type", sa.String(length=100), nullable=False),
        sa.Column("payload", sa.JSON(), nullable=False),
        sa.Column("priority", sa.String(length=20), nullable=False),
        sa.Column("failure_reason", sa.Text(), nullable=False),
        sa.Column("failed_at", sa.DateTime(timezone=True), nullable=False),
        sa.ForeignKeyConstraint(
            ["original_job_id"],
            ["jobs.id"],
        ),
    )

def downgrade() -> None:
    op.drop_table("dead_letter_jobs")
    # ### end Alembic commands ###
