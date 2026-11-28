"""Demonstrations of SQLite lost updates, lock upgrades, and safe concurrency patterns."""

from __future__ import annotations

import sqlite3
import threading
from dataclasses import dataclass
from pathlib import Path
from typing import Tuple

from src.query_boundary import init_schema, seed_accounts


@dataclass(frozen=True)
class DebitOutcome:
    """Result of a single debit attempt."""

    worker: str
    succeeded: bool
    read_balance: int
    written_balance: int
    error: str = ""


def _open_conn(
    db_path: Path,
    isolation_level: str | None,
    timeout_sec: float = 0.05,
    wal: bool = False,
) -> sqlite3.Connection:
    conn = sqlite3.connect(
        str(db_path),
        timeout=timeout_sec,
        isolation_level=isolation_level,
        check_same_thread=False,
    )
    if wal:
        conn.execute("PRAGMA journal_mode=WAL")
    conn.execute(f"PRAGMA busy_timeout = {int(timeout_sec * 1000)}")
    return conn


def setup_db(db_path: Path, initial_balance: int = 100, wal: bool = False) -> None:
    """Create a fresh SQLite database with one synthetic account (id=1, alice)."""
    if db_path.exists():
        db_path.unlink()
    conn = _open_conn(db_path, isolation_level="", wal=wal)
    try:
        init_schema(conn)
        seed_accounts(conn, rows=((1, "alice", initial_balance),))
    finally:
        conn.close()


def read_balance(db_path: Path, account_id: int = 1) -> Tuple[int, int]:
    """Return (balance, version) for account_id."""
    conn = _open_conn(db_path, isolation_level=None)
    try:
        row = conn.execute(
            "SELECT balance, version FROM accounts WHERE id = ?",
            (account_id,),
        ).fetchone()
        if row is None:
            raise KeyError(f"missing account {account_id}")
        return int(row[0]), int(row[1])
    finally:
        conn.close()


def run_unsafe_lost_update(
    db_path: Path,
    debit_a: int = 30,
    debit_b: int = 40,
    check_sufficient: bool = False,
) -> Tuple[DebitOutcome, DebitOutcome, int]:
    """
    Demonstrate a lost update with two independent autocommit connections.

    Both connections read the initial balance before either writes. Both then
    write back `read_balance - debit`, so the second write silently overwrites
    the first update.
    """
    conn_a = _open_conn(db_path, isolation_level=None)
    conn_b = _open_conn(db_path, isolation_level=None)
    try:
        bal_a = conn_a.execute(
            "SELECT balance FROM accounts WHERE id = 1"
        ).fetchone()[0]
        bal_b = conn_b.execute(
            "SELECT balance FROM accounts WHERE id = 1"
        ).fetchone()[0]

        if check_sufficient and bal_a < debit_a:
            out_a = DebitOutcome("A", False, bal_a, bal_a, "insufficient_funds")
        else:
            new_a = bal_a - debit_a
            conn_a.execute(
                "UPDATE accounts SET balance = ? WHERE id = 1", (new_a,)
            )
            out_a = DebitOutcome("A", True, bal_a, new_a)

        if check_sufficient and bal_b < debit_b:
            out_b = DebitOutcome("B", False, bal_b, bal_b, "insufficient_funds")
        else:
            new_b = bal_b - debit_b
            conn_b.execute(
                "UPDATE accounts SET balance = ? WHERE id = 1", (new_b,)
            )
            out_b = DebitOutcome("B", True, bal_b, new_b)
    finally:
        conn_a.close()
        conn_b.close()

    final_balance, _ = read_balance(db_path)
    return out_a, out_b, final_balance


def run_deferred_lock_upgrade_failure(
    db_path: Path,
    debit_a: int = 30,
    debit_b: int = 40,
) -> Tuple[bool, bool, str]:
    """
    Demonstrate why `BEGIN` (DEFERRED) across two readers fails on write upgrade.

    Both connections open a DEFERRED transaction and SELECT first, acquiring
    SHARED locks (or snapshots in WAL). When both attempt to UPDATE, SQLite
    cannot upgrade both and raises OperationalError (SQLITE_BUSY).
    """
    conn_a = _open_conn(db_path, isolation_level=None, timeout_sec=0.1)
    conn_b = _open_conn(db_path, isolation_level=None, timeout_sec=0.1)
    a_ok = False
    b_ok = False
    err_msg = ""
    try:
        conn_a.execute("BEGIN DEFERRED")
        conn_b.execute("BEGIN DEFERRED")
        bal_a = conn_a.execute(
            "SELECT balance FROM accounts WHERE id = 1"
        ).fetchone()[0]
        bal_b = conn_b.execute(
            "SELECT balance FROM accounts WHERE id = 1"
        ).fetchone()[0]

        try:
            conn_a.execute(
                "UPDATE accounts SET balance = ? WHERE id = 1", (bal_a - debit_a,)
            )
            a_ok = True
        except sqlite3.OperationalError as exc:
            err_msg = str(exc)

        try:
            conn_b.execute(
                "UPDATE accounts SET balance = ? WHERE id = 1", (bal_b - debit_b,)
            )
            b_ok = True
        except sqlite3.OperationalError as exc:
            if not err_msg:
                err_msg = str(exc)

        if a_ok:
            conn_a.execute("COMMIT")
        else:
            conn_a.execute("ROLLBACK")
        if b_ok:
            conn_b.execute("COMMIT")
        else:
            conn_b.execute("ROLLBACK")
    finally:
        conn_a.close()
        conn_b.close()

    return a_ok, b_ok, err_msg


def debit_atomic_sql(conn: sqlite3.Connection, account_id: int, amount: int) -> bool:
    """Fix A: single atomic UPDATE with balance predicate inside the engine."""
    if amount <= 0:
        raise ValueError("debit amount must be positive")
    cur = conn.execute(
        """
        UPDATE accounts
        SET balance = balance - ?, version = version + 1
        WHERE id = ? AND balance >= ?
        """,
        (amount, account_id, amount),
    )
    conn.commit()
    return cur.rowcount == 1


def debit_immediate_tx(
    db_path: Path,
    account_id: int,
    amount: int,
    timeout_sec: float = 2.0,
) -> Tuple[bool, int]:
    """Fix B: acquire write lock upfront with BEGIN IMMEDIATE before reading."""
    if amount <= 0:
        raise ValueError("debit amount must be positive")
    conn = _open_conn(db_path, isolation_level=None, timeout_sec=timeout_sec)
    try:
        conn.execute("BEGIN IMMEDIATE")
        try:
            row = conn.execute(
                "SELECT balance FROM accounts WHERE id = ?",
                (account_id,),
            ).fetchone()
            if row is None:
                raise KeyError(f"missing account {account_id}")
            current = int(row[0])
            if current < amount:
                conn.execute("ROLLBACK")
                return False, current
            new_balance = current - amount
            conn.execute(
                "UPDATE accounts SET balance = ?, version = version + 1 WHERE id = ?",
                (new_balance, account_id),
            )
            conn.execute("COMMIT")
            return True, new_balance
        except Exception:
            if conn.in_transaction:
                conn.execute("ROLLBACK")
            raise
    finally:
        conn.close()


def debit_optimistic_cas(
    conn: sqlite3.Connection,
    account_id: int,
    amount: int,
) -> bool:
    """Fix C: optimistic concurrency control using an explicit version column."""
    if amount <= 0:
        raise ValueError("debit amount must be positive")
    row = conn.execute(
        "SELECT balance, version FROM accounts WHERE id = ?",
        (account_id,),
    ).fetchone()
    if row is None:
        raise KeyError(f"missing account {account_id}")
    current_balance, current_version = int(row[0]), int(row[1])
    if current_balance < amount:
        return False
    cur = conn.execute(
        """
        UPDATE accounts
        SET balance = ?, version = version + 1
        WHERE id = ? AND version = ? AND balance >= ?
        """,
        (current_balance - amount, account_id, current_version, amount),
    )
    conn.commit()
    return cur.rowcount == 1


def run_concurrent_immediate_debits(
    db_path: Path,
    debit_a: int,
    debit_b: int,
) -> Tuple[Tuple[bool, int], Tuple[bool, int], int]:
    """Run two concurrent threads using BEGIN IMMEDIATE synchronized at a barrier."""
    barrier = threading.Barrier(2)
    results: dict[str, Tuple[bool, int]] = {}

    def worker(name: str, amount: int) -> None:
        barrier.wait()
        results[name] = debit_immediate_tx(db_path, 1, amount, timeout_sec=5.0)

    t1 = threading.Thread(target=worker, args=("A", debit_a))
    t2 = threading.Thread(target=worker, args=("B", debit_b))
    t1.start()
    t2.start()
    t1.join()
    t2.join()

    final_balance, _ = read_balance(db_path)
    return results["A"], results["B"], final_balance
