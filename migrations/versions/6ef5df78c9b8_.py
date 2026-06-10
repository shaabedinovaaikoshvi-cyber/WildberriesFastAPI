"""empty message

Revision ID: 6ef5df78c9b8
Revises: f666a4126c2c
Create Date: 2026-06-07 16:26:05.041697

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '6ef5df78c9b8'
down_revision: Union[str, Sequence[str], None] = 'f666a4126c2c'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    pass


def downgrade() -> None:
    """Downgrade schema."""
    pass
