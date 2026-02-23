"""ETL pipeline — orchestrates loading, enrichment, and storage."""

import json

from .config import CSV_PATH, DB_PATH
from .enricher import Enricher
from .loader import load_feedback
from .store import connect, create_tables, insert_enriched


def run() -> None:
    """Execute the full ETL pipeline."""
    print(f"Loading feedback from {CSV_PATH.name}...")
    df = load_feedback(CSV_PATH)
    print(f"  Loaded {len(df)} entries")

    print("Connecting to database...")
    conn = connect(DB_PATH)
    create_tables(conn)

    print("Enriching feedback with LLM analysis...")
    enricher = Enricher()

    for i, row in df.iterrows():
        analysis = enricher.analyze(row["feedback"])

        enriched = {
            "id": int(row["id"]),
            "customer_id": row["customer_id"],
            "date": str(row["date"].date()),
            "product": row["product"],
            "feedback": row["feedback"],
            "sentiment": analysis.sentiment.value,
            "topics": json.dumps(analysis.topics),
            "summary": analysis.summary,
        }

        insert_enriched(conn, enriched)
        print(f"  [{i + 1}/{len(df)}] {row['product']:20s} -> {analysis.sentiment.value}")

    conn.close()
    print(f"\nDone. Results saved to {DB_PATH.name}")


def main() -> None:
    """Entry point for the 'uv run enrich' command."""
    run()
