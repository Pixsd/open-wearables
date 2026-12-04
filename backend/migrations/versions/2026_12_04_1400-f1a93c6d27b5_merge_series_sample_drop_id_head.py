"""merge series sample drop id head

Revision ID: f1a93c6d27b5
Revises: d2e84b7a10c9, bad2e0ed50a3

"""

from typing import Sequence, Union

# revision identifiers, used by Alembic.
revision: str = "f1a93c6d27b5"
down_revision: Union[str, Sequence[str], None] = ("d2e84b7a10c9", "bad2e0ed50a3")
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    pass


def downgrade() -> None:
    pass
