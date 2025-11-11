"""add phone user

Revision ID: 2e5d4c318fde
Revises: c6ec4be39492
Create Date: 2025-07-09 16:21:43.741287

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '2e5d4c318fde'
down_revision: Union[str, Sequence[str], None] = 'c6ec4be39492'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade():
    op.add_column('users', sa.Column('phone_number', sa.String(), nullable=True))
    pass


def downgrade():
    op.drop_column('users', 'phone_number')
    pass
