"""create-bum-fk

Revision ID: 5072a89fe4be
Revises: eef092861ada
Create Date: 2025-07-11 12:13:13.720080

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '5072a89fe4be'
down_revision: Union[str, Sequence[str], None] = 'eef092861ada'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.add_column('bum', sa.Column('owner_id', sa.Integer(), primary_key=True))
    op.create_foreign_key('bum_busers_fk', source_table="bum", referent_table="bum-users", local_cols=['owner_id'], remote_cols=['id'], ondelete="CASCADE")
    pass


def downgrade() -> None:
    op.drop_constraint('bum_busers_fk', table_name="bum")
    op.drop_column('bum', 'owner_id')
    pass
