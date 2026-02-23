# Customer Feedback Analysis Pipeline

ETL pipeline that enriches raw customer feedback with AI-powered sentiment analysis, topic extraction, and summarization. Combines traditional data tools (pandas, SQLite) with LLM structured outputs for automated text analysis.

![Pipeline enriching 25 feedback entries with LLM analysis](docs/pipeline-run.png)

## What This Demonstrates

- **ETL pipeline design**: Extract from CSV, transform with LLM enrichment, load into SQLite
- **LLM structured outputs**: Forcing the model to return validated JSON, not free-form text
- **SQL + pandas**: Data storage, querying, and analysis
- **Batch processing**: Efficient API usage with progress tracking
- **When to use AI**: LLMs for classification and extraction, SQL for aggregation and filtering

## How It Works

    1. Load raw customer feedback from CSV (pandas)
    2. Send each entry to OpenAI for structured analysis:
       - Sentiment classification (positive/negative/neutral/mixed)
       - Topic extraction (what the feedback is about)
       - One-line summary
    3. Store enriched results in SQLite
    4. Query the database for insights

![Query results showing sentiment breakdown by product](docs/query-results.png)

## Setup

    git clone <repo-url>
    cd feedback-pipeline
    uv sync
    export OPENAI_API_KEY='your-key-here'

Run the pipeline:

    uv run enrich

Query results:

    uv run query

## Testing

    uv run pytest -v

All tests use mocked dependencies — no API keys needed.

## Project Structure

    src/feedback_pipeline/
        config.py       - Settings and model configuration
        models.py       - Pydantic models for structured LLM output
        loader.py       - CSV loading and validation with pandas
        enricher.py     - LLM-powered sentiment and topic analysis
        store.py        - SQLite storage and query layer
        pipeline.py     - Orchestrates the full ETL flow
        query_cli.py    - Interactive query interface
    data/               - Sample customer feedback CSV
    tests/              - Unit and integration tests
