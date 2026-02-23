"""Data models — defines the structure of raw and enriched feedback."""

from enum import Enum

from pydantic import BaseModel, Field


class Sentiment(str, Enum):
    """Constrained sentiment categories for classification."""

    POSITIVE = "positive"
    NEGATIVE = "negative"
    NEUTRAL = "neutral"
    MIXED = "mixed"


class FeedbackAnalysis(BaseModel):
    """Structured output the LLM must return for each feedback entry."""

    sentiment: Sentiment = Field(description="Overall sentiment of the feedback")
    topics: list[str] = Field(description="Key topics mentioned (e.g. 'app performance', 'billing error')")
    summary: str = Field(description="One-sentence summary of the feedback")
