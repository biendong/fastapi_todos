"""seed admin user

Revision ID: 3ebc4cfd7779
Revises: 0001_init
Create Date: 2025-12-13 20:44:35.607936

"""

import os
from dotenv import load_dotenv
import logging

from typing import Sequence, Union
from alembic import op
import sqlalchemy as sa

from app.utils.password import hash_password

def setup_logging(level=logging.INFO):
    logging.basicConfig(
        level=level,
        format='%(asctime)s %(levelname)s %(name)s %(message)s'
    )

load_dotenv()
logger = logging.getLogger(__name__)
setup_logging()

# revision identifiers, used by Alembic.
revision: str = '3ebc4cfd7779'
down_revision: Union[str, Sequence[str], None] = '0001_init'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None

def upgrade() -> None:
    conn = op.get_bind()

    # ---- ADMIN CREDENTIALS ----
    ADMIN_EMAIL = "admin@todo.local"
    ADMIN_USERNAME = "admin"
    ADMIN_PASSWORD = os.getenv("ADMIN_PASSWORD", "admin123")  # 🔴 change in production!
    logger.info(f"ADMIN_PASSWORD: {ADMIN_PASSWORD}")

    # Check if admin already exists
    result = conn.execute(
        sa.text("SELECT id FROM users WHERE username = :username"),
        {"username": ADMIN_USERNAME},
    ).fetchone()

    if result:
        return  # admin already exists

    conn.execute(
        sa.text("""
            INSERT INTO users (
                email,
                username,
                first_name,
                last_name,
                hashed_password,
                is_active,
                is_admin
            ) VALUES (
                :email,
                :username,
                :first_name,
                :last_name,
                :hashed_password,
                true,
                true
            )
        """),
        {
            "email": ADMIN_EMAIL,
            "username": ADMIN_USERNAME,
            "first_name": "System",
            "last_name": "Admin",
            "hashed_password": hash_password(ADMIN_PASSWORD),
        },
    )

def downgrade() -> None:
    conn = op.get_bind()
    conn.execute(
        sa.text("DELETE FROM users WHERE username = 'admin'")
    )
