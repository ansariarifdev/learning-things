"""Query trust boundaries: string interpolation vs parameterized queries and allowlists."""

from __future__ import annotations

import sqlite3
from dataclasses import dataclass
from typing import Iterable, List, Tuple

ALLOWED_SORT_COLUMNS = {
    "id": "id",
    "owner": "owner",
    "balance": "balance",
}

ALLOWED_SORT_DIRECTIONS = {
    "asc": "ASC",
    "desc": "DESC",
}


@dataclass(frozen=True)
class AccountRow:
    account_id: int
    owner: str
    balance: int
    version: int


def init_schema(conn: sqlite3.Connection) -> None:
    """Create the synthetic accounts table and index."""
    conn.execute(
        """
        CREATE TABLE IF NOT EXISTS accounts (
            id INTEGER PRIMARY KEY,
            owner TEXT NOT NULL UNIQUE,
            balance INTEGER NOT NULL CHECK (balance >= 0),
            version INTEGER NOT NULL DEFAULT 1
        )
        """
    )
    conn.execute(
        "CREATE INDEX IF NOT EXISTS idx_accounts_owner ON accounts (owner)"
    )
    conn.commit()


def seed_accounts(
    conn: sqlite3.Connection,
    rows: Iterable[Tuple[int, str, int]] = (
        (1, "alice", 100),
        (2, "bob", 250),
        (3, "carol", 500),
    ),
) -> None:
    """Populate synthetic test accounts."""
    conn.execute("DELETE FROM accounts")
    conn.executemany(
        "INSERT INTO accounts (id, owner, balance, version) VALUES (?, ?, ?, 1)",
        list(rows),
    )
    conn.commit()


def fetch_owner_unsafe(conn: sqlite3.Connection, owner_input: str) -> List[AccountRow]:
    """Vulnerable lookup: interpolates untrusted text directly into SQL."""
    sql = (
        "SELECT id, owner, balance, version FROM accounts "
        f"WHERE owner = '{owner_input}' ORDER BY id ASC"
    )
    rows = conn.execute(sql).fetchall()
    return [AccountRow(*row) for row in rows]


def fetch_owner_safe(
    conn: sqlite3.Connection,
    owner_input: str,
    sort_col: str = "id",
    sort_dir: str = "asc",
) -> List[AccountRow]:
    """Safe lookup: binds data with ? and maps identifiers through strict allowlists."""
    if sort_col not in ALLOWED_SORT_COLUMNS:
        raise ValueError(f"disallowed sort column: {sort_col!r}")
    if sort_dir not in ALLOWED_SORT_DIRECTIONS:
        raise ValueError(f"disallowed sort direction: {sort_dir!r}")

    col_sql = ALLOWED_SORT_COLUMNS[sort_col]
    dir_sql = ALLOWED_SORT_DIRECTIONS[sort_dir]
    sql = (
        f"SELECT id, owner, balance, version FROM accounts "
        f"WHERE owner = ? ORDER BY {col_sql} {dir_sql}"
    )
    rows = conn.execute(sql, (owner_input,)).fetchall()
    return [AccountRow(*row) for row in rows]


def explain_owner_query(conn: sqlite3.Connection, owner_input: str) -> List[str]:
    """Return SQLite EXPLAIN QUERY PLAN detail lines for the parameterized lookup."""
    rows = conn.execute(
        "EXPLAIN QUERY PLAN SELECT id, owner, balance, version FROM accounts WHERE owner = ?",
        (owner_input,),
    ).fetchall()
    return [str(row[-1]) for row in rows]
