"""Tests for SQLite storage and query layer."""

import json

import pytest

from feedback_pipeline.store import (
    connect,
    create_tables,
    insert_enriched,
    query_all,
    query_by_product,
    query_by_sentiment,
    summary_by_sentiment,
)


@pytest.fixture
def db(tmp_path):
    """Create a temporary in-memory-like database for testing."""
    conn = connect(tmp_path / "test.db")
    create_tables(conn)
    return conn


@pytest.fixture
def sample_row():
    return {
        "id": 1,
        "customer_id": "C-1001",
        "date": "2025-11-03",
        "product": "Mobile App",
        "feedback": "App crashes all the time.",
        "sentiment": "negative",
        "topics": json.dumps(["crashes", "stability"]),
        "summary": "App frequently crashes.",
    }


class TestCreateAndInsert:
    def test_insert_and_query(self, db, sample_row):
        insert_enriched(db, sample_row)
        df = query_all(db)
        assert len(df) == 1
        assert df.iloc[0]["sentiment"] == "negative"

    def test_replace_on_duplicate_id(self, db, sample_row):
        insert_enriched(db, sample_row)
        sample_row["sentiment"] = "mixed"
        insert_enriched(db, sample_row)
        df = query_all(db)
        assert len(df) == 1
        assert df.iloc[0]["sentiment"] == "mixed"


class TestQueries:
    @pytest.fixture(autouse=True)
    def seed_data(self, db):
        """Insert several rows before each test in this class."""
        rows = [
            {"id": 1, "customer_id": "C-1", "date": "2025-11-03", "product": "Mobile App",
             "feedback": "Great app", "sentiment": "positive", "topics": "[]", "summary": "Positive review."},
            {"id": 2, "customer_id": "C-2", "date": "2025-11-04", "product": "Website",
             "feedback": "Broken links", "sentiment": "negative", "topics": "[]", "summary": "Negative review."},
            {"id": 3, "customer_id": "C-3", "date": "2025-11-05", "product": "Mobile App",
             "feedback": "Decent overall", "sentiment": "mixed", "topics": "[]", "summary": "Mixed review."},
        ]
        for row in rows:
            insert_enriched(db, row)
        self.conn = db

    def test_query_by_sentiment(self):
        df = query_by_sentiment(self.conn, "positive")
        assert len(df) == 1
        assert df.iloc[0]["product"] == "Mobile App"

    def test_query_by_product(self):
        df = query_by_product(self.conn, "Mobile App")
        assert len(df) == 2

    def test_summary_by_sentiment(self):
        df = summary_by_sentiment(self.conn)
        assert len(df) == 3
        counts = dict(zip(df["sentiment"], df["count"]))
        assert counts["positive"] == 1
        assert counts["negative"] == 1
        assert counts["mixed"] == 1
