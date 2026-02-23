"""SQLite store — persists enriched feedback for querying."""

import json
import sqlite3
from pathlib import Path

import pandas as pd


def connect(db_path: Path) -> sqlite3.Connection:
    """Open a connection to the SQLite database, creating it if needed."""
    conn = sqlite3.connect(db_path)
    conn.row_factory = sqlite3.Row
    return conn


def create_tables(conn: sqlite3.Connection) -> None:
    """Create the feedback table if it doesn't exist."""
    conn.execute("""
        CREATE TABLE IF NOT EXISTS feedback (
            id INTEGER PRIMARY KEY,
            customer_id TEXT NOT NULL,
            date TEXT NOT NULL,
            product TEXT NOT NULL,
            feedback TEXT NOT NULL,
            sentiment TEXT NOT NULL,
            topics TEXT NOT NULL,
            summary TEXT NOT NULL
        )
    """)
    conn.commit()


def insert_enriched(conn: sqlite3.Connection, row: dict) -> None:
    """Insert one enriched feedback record.

    Args:
        conn: Database connection.
        row: Dict with all feedback fields including LLM analysis.
    """
    conn.execute(
        """
        INSERT OR REPLACE INTO feedback
            (id, customer_id, date, product, feedback, sentiment, topics, summary)
        VALUES
            (:id, :customer_id, :date, :product, :feedback, :sentiment, :topics, :summary)
        """,
        row,
    )
    conn.commit()


def query_all(conn: sqlite3.Connection) -> pd.DataFrame:
    """Return all enriched feedback as a DataFrame."""
    return pd.read_sql_query("SELECT * FROM feedback", conn)


def query_by_sentiment(conn: sqlite3.Connection, sentiment: str) -> pd.DataFrame:
    """Return feedback filtered by sentiment."""
    return pd.read_sql_query(
        "SELECT * FROM feedback WHERE sentiment = ?",
        conn,
        params=(sentiment,),
    )


def query_by_product(conn: sqlite3.Connection, product: str) -> pd.DataFrame:
    """Return feedback filtered by product."""
    return pd.read_sql_query(
        "SELECT * FROM feedback WHERE product = ?",
        conn,
        params=(product,),
    )


def summary_by_sentiment(conn: sqlite3.Connection) -> pd.DataFrame:
    """Count feedback entries grouped by sentiment."""
    return pd.read_sql_query(
        "SELECT sentiment, COUNT(*) as count FROM feedback GROUP BY sentiment ORDER BY count DESC",
        conn,
    )


def summary_by_product(conn: sqlite3.Connection) -> pd.DataFrame:
    """Count feedback entries grouped by product and sentiment."""
    return pd.read_sql_query(
        """
        SELECT product, sentiment, COUNT(*) as count
        FROM feedback
        GROUP BY product, sentiment
        ORDER BY product, count DESC
        """,
        conn,
    )
