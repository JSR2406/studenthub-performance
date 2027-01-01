"""Align model fields to the existing plural users/tasks tables."""
from alembic import op
import sqlalchemy as sa

revision = "002"
down_revision = "001"
branch_labels = None
depends_on = None

def upgrade():
    op.add_column("users", sa.Column("full_name", sa.String(), nullable=True))
    op.add_column("tasks", sa.Column("description", sa.String(), nullable=True))
    op.add_column("tasks", sa.Column("due_date", sa.DateTime(), nullable=True))

def downgrade():
    op.drop_column("tasks", "due_date")
    op.drop_column("tasks", "description")
    op.drop_column("users", "full_name")
