"""add column

Revision ID: c6ec4be39492
Revises: 206f1d8f284d
Create Date: 2025-07-09 16:09:04.784226

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = 'c6ec4be39492'
down_revision: Union[str, Sequence[str], None] = '206f1d8f284d'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade():
    op.add_column('bum',sa.Column("content",sa.String(), nullable=True))
    pass


def downgrade() -> None:
    op.drop_column('bum','content')
    pass
