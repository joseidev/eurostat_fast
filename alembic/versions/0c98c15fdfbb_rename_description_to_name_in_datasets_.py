"""rename description to name in datasets table

Revision ID: 0c98c15fdfbb
Revises: 9a9e0e6b6b6a
Create Date: 2025-09-06 14:14:57.128992

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '0c98c15fdfbb'
down_revision: Union[str, Sequence[str], None] = '9a9e0e6b6b6a'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    op.alter_column('datasets', 'description', new_column_name='name')


def downgrade() -> None:
    """Downgrade schema."""
    op.alter_column('datasets', 'name', new_column_name='description')
