"""Initial database schema

Revision ID: 0001_init
Revises:
Create Date: 2025-12-07 12:00:00
"""
from alembic import op
import sqlalchemy as sa

revision = "0001_init"
down_revision = None
branch_labels = None
depends_on = None

def upgrade():
    # --- companies ---
    op.create_table(
        "companies",
        sa.Column("id", sa.Integer, primary_key=True),
        sa.Column("name", sa.String, nullable=False, unique=True),
        sa.Column("description", sa.String),
        sa.Column("mode", sa.String),
        sa.Column("rating", sa.Integer),
    )

    # --- users ---
    op.create_table(
        "users",
        sa.Column("id", sa.Integer, primary_key=True),
        sa.Column("email", sa.String, nullable=False, unique=True),
        sa.Column("username", sa.String, nullable=False, unique=True),
        sa.Column("first_name", sa.String),
        sa.Column("last_name", sa.String),
        sa.Column("hashed_password", sa.String, nullable=False),
        sa.Column("is_active", sa.Boolean, nullable=False, server_default="true"),
        sa.Column("is_admin", sa.Boolean, nullable=False, server_default="false"),
        sa.Column("company_id", sa.Integer, sa.ForeignKey("companies.id")),
    )

    # --- tasks ---
    op.create_table(
        "tasks",
        sa.Column("id", sa.Integer, primary_key=True),
        sa.Column("summary", sa.String, nullable=False),
        sa.Column("description", sa.String),
        sa.Column("status", sa.String, server_default="todo"),
        sa.Column("priority", sa.Integer, server_default="0"),
        sa.Column("user_id", sa.Integer, sa.ForeignKey("users.id"), nullable=False),
    )

def downgrade():
    op.drop_table("tasks")
    op.drop_table("users")
    op.drop_table("companies")
