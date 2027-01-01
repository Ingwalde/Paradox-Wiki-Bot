"""diacritics-insensitive, trigram-indexed search

Adds the unaccent + pg_trgm extensions, the IMMUTABLE f_unaccent wrapper, and
GIN/pg_trgm indexes on the normalized title and redirect_title. The SQL lives in
paradox_bot.storage.SEARCH_DDL so the migration and the test fixture apply the
exact same statements. These touch the seed-managed pages/redirects tables,
which Alembic's autogenerate ignores, so the migration is hand-written.

Revision ID: 2b7e1c9a4f10
Revises: 8045f33fc077
Create Date: 2027-01-01 00:00:00.000000
"""
from __future__ import annotations

from collections.abc import Sequence

from alembic import op

from paradox_bot.storage import SEARCH_DDL

revision: str = "2b7e1c9a4f10"
down_revision: str | Sequence[str] | None = "8045f33fc077"
branch_labels: str | Sequence[str] | None = None
depends_on: str | Sequence[str] | None = None


def upgrade() -> None:
    for statement in SEARCH_DDL:
        op.execute(statement)


def downgrade() -> None:
    op.execute("DROP INDEX IF EXISTS ix_redirects_norm_trgm")
    op.execute("DROP INDEX IF EXISTS ix_pages_norm_trgm")
    op.execute("DROP FUNCTION IF EXISTS f_unaccent(text)")
    # The unaccent and pg_trgm extensions are left in place: dropping them is
    # outside this migration's concern and could affect anything else using them.
