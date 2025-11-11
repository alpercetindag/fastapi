"""create bum-users

Revision ID: eef092861ada
Revises: 2e5d4c318fde
Create Date: 2025-07-11 12:08:49.921419

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = 'eef092861ada'
down_revision: Union[str, Sequence[str], None] = '2e5d4c318fde'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.create_table('bum-users', sa.Column('id', sa.Integer(), nullable=False, primary_key=True), sa.Column('email', sa.String(), unique=True))
    pass


def downgrade() -> None:
    op.drop_table('bum-users')
    pass
