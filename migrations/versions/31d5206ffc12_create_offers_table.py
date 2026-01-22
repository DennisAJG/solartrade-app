"""create offers table

Revision ID: 31d5206ffc12
Revises: d0961ed717fe
Create Date: 2026-01-20 17:13:37.149705

"""
from typing import Sequence, Union
from sqlalchemy.dialects import postgresql


from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '31d5206ffc12'
down_revision: Union[str, Sequence[str], None] = 'd0961ed717fe'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.create_table(
        "offers",
        sa.Column("id", postgresql.UUID(as_uuid=True), primary_key=True, nullable=False),
        sa.Column("seller_id", postgresql.UUID(as_uuid=True), nullable=False),
        sa.Column("region", sa.String(), nullable=False),
        sa.Column("energy_type", sa.String(), nullable=False),
        sa.Column("price_kwh", sa.Numeric(10, 4), nullable=False),
        sa.Column("status", sa.String(), nullable=False, server_default="active"),
        sa.Column("created_at", sa.DateTime(), nullable=False),
        sa.ForeignKeyConstraint(["seller_id"], ["users.id"]),
    )
    op.create_index("ix_offers_seller_id", "offers", ["seller_id"], unique=False)
    op.create_index("ix_offers_status", "offers", ["status"], unique=False)


def downgrade() -> None:
    op.drop_index("ix_offers_status", table_name="offers", if_exists=True)
    op.drop_index("ix_offers_seller_id", table_name="offers", if_exists=True)
    op.drop_table("offers", if_exists=True)