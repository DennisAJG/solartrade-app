"""create offers table

Revision ID: b2fa25aff2ae
Revises: 31d5206ffc12
Create Date: 2026-01-20 17:19:52.942052

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = 'b2fa25aff2ae'
down_revision: Union[str, Sequence[str], None] = '31d5206ffc12'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    pass


def downgrade() -> None:
    """Downgrade schema."""
    pass
