"""Tests for Pydantic models and enum validation."""

import pytest
from pydantic import ValidationError

from feedback_pipeline.models import FeedbackAnalysis, Sentiment


class TestSentiment:
    def test_valid_values(self):
        assert Sentiment("positive") == Sentiment.POSITIVE
        assert Sentiment("negative") == Sentiment.NEGATIVE
        assert Sentiment("neutral") == Sentiment.NEUTRAL
        assert Sentiment("mixed") == Sentiment.MIXED

    def test_invalid_value_raises(self):
        with pytest.raises(ValueError):
            Sentiment("somewhat positive")


class TestFeedbackAnalysis:
    def test_valid_analysis(self):
        analysis = FeedbackAnalysis(
            sentiment=Sentiment.POSITIVE,
            topics=["app performance", "ui design"],
            summary="Customer loves the new update.",
        )
        assert analysis.sentiment == Sentiment.POSITIVE
        assert len(analysis.topics) == 2

    def test_invalid_sentiment_rejected(self):
        with pytest.raises(ValidationError):
            FeedbackAnalysis(
                sentiment="great",
                topics=["test"],
                summary="Test summary.",
            )

    def test_empty_topics_allowed(self):
        analysis = FeedbackAnalysis(
            sentiment=Sentiment.NEUTRAL,
            topics=[],
            summary="No specific topics.",
        )
        assert analysis.topics == []
