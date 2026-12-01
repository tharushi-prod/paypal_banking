# File: backend/app/db.py
"""Thin read-only access to the bank database."""
import sqlite3
from .config import BANK_DB_PATH


def query(sql, params=()):
    conn = sqlite3.connect(f"file:{BANK_DB_PATH}?mode=ro", uri=True)
    conn.row_factory = sqlite3.Row
    try:
        return [dict(r) for r in conn.execute(sql, params)]
    finally:
        conn.close()
