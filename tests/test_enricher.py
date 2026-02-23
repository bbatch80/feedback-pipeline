"""Tests for LLM enricher using mocked OpenAI responses."""

from unittest.mock import MagicMock, patch

from feedback_pipeline.enricher import Enricher
from feedback_pipeline.models import FeedbackAnalysis, Sentiment


class TestEnricher:
    @patch("feedback_pipeline.enricher.get_api_key", return_value="fake-key")
    @patch("feedback_pipeline.enricher.OpenAI")
    def test_analyze_returns_feedback_analysis(self, mock_openai_cls, mock_key):
        # Build the mock response that .parse() would return
        mock_parsed = FeedbackAnalysis(
            sentiment=Sentiment.NEGATIVE,
            topics=["app crashes", "account balance"],
            summary="App crashes when checking balance.",
        )
        mock_response = MagicMock()
        mock_response.choices = [MagicMock()]
        mock_response.choices[0].message.parsed = mock_parsed

        mock_client = mock_openai_cls.return_value
        mock_client.beta.chat.completions.parse.return_value = mock_response

        enricher = Enricher()
        result = enricher.analyze("The app crashes every time I check my balance.")

        assert isinstance(result, FeedbackAnalysis)
        assert result.sentiment == Sentiment.NEGATIVE
        assert "app crashes" in result.topics

    @patch("feedback_pipeline.enricher.get_api_key", return_value="fake-key")
    @patch("feedback_pipeline.enricher.OpenAI")
    def test_analyze_passes_feedback_as_user_message(self, mock_openai_cls, mock_key):
        mock_parsed = FeedbackAnalysis(
            sentiment=Sentiment.POSITIVE,
            topics=["speed"],
            summary="Fast app.",
        )
        mock_response = MagicMock()
        mock_response.choices = [MagicMock()]
        mock_response.choices[0].message.parsed = mock_parsed

        mock_client = mock_openai_cls.return_value
        mock_client.beta.chat.completions.parse.return_value = mock_response

        enricher = Enricher()
        enricher.analyze("Love the speed!")

        # Verify the feedback text was sent as the user message
        call_kwargs = mock_client.beta.chat.completions.parse.call_args[1]
        messages = call_kwargs["messages"]
        assert messages[-1]["role"] == "user"
        assert messages[-1]["content"] == "Love the speed!"
