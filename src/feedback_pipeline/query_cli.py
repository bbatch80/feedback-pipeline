"""Interactive query interface for exploring enriched feedback."""

from .config import DB_PATH
from .store import (
    connect,
    query_all,
    query_by_product,
    query_by_sentiment,
    summary_by_product,
    summary_by_sentiment,
)

MENU = """
Commands:
  all                  - Show all enriched feedback
  sentiment <value>    - Filter by sentiment (positive/negative/neutral/mixed)
  product <name>       - Filter by product (Mobile App/Website/Billing/Customer Support)
  summary              - Sentiment counts
  breakdown            - Sentiment counts by product
  quit                 - Exit
"""


def display(df, columns=None):
    """Print a DataFrame to the terminal."""
    if columns:
        df = df[columns]
    if df.empty:
        print("  No results found.")
    else:
        print(df.to_string(index=False))
    print()


def main() -> None:
    """Run the interactive query loop."""
    if not DB_PATH.exists():
        print(f"Database not found: {DB_PATH}")
        print("Run the enrichment pipeline first: uv run enrich")
        return

    conn = connect(DB_PATH)
    print("Feedback Query Tool")
    print(MENU)

    while True:
        try:
            user_input = input("query> ").strip()
        except (EOFError, KeyboardInterrupt):
            break

        if not user_input:
            continue

        parts = user_input.split(maxsplit=1)
        command = parts[0].lower()
        arg = parts[1] if len(parts) > 1 else None

        if command == "quit":
            break
        elif command == "all":
            display(query_all(conn), ["id", "product", "sentiment", "summary"])
        elif command == "sentiment":
            if not arg:
                print("  Usage: sentiment <positive|negative|neutral|mixed>")
                continue
            display(query_by_sentiment(conn, arg), ["id", "product", "feedback", "summary"])
        elif command == "product":
            if not arg:
                print("  Usage: product <Mobile App|Website|Billing|Customer Support>")
                continue
            display(query_by_product(conn, arg), ["id", "sentiment", "feedback", "summary"])
        elif command == "summary":
            display(summary_by_sentiment(conn))
        elif command == "breakdown":
            display(summary_by_product(conn))
        else:
            print(f"  Unknown command: {command}")
            print(MENU)

    conn.close()
    print("Goodbye.")
