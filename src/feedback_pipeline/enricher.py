"""LLM enricher — classifies sentiment, extracts topics, and summarizes feedback."""

from openai import OpenAI

from .config import MAX_TOKENS, MODEL, TEMPERATURE, get_api_key
from .models import FeedbackAnalysis

SYSTEM_PROMPT = (
    "You are a customer feedback analyst. For each piece of feedback, "
    "classify the sentiment, extract the key topics, and write a one-sentence summary. "
    "Be precise and consistent in your classifications."
)


class Enricher:
    """Sends feedback text to the LLM and returns structured analysis."""

    def __init__(self) -> None:
        self._client = OpenAI(api_key=get_api_key())

    def analyze(self, feedback_text: str) -> FeedbackAnalysis:
        """Analyze a single piece of customer feedback.

        Args:
            feedback_text: The raw feedback string from the customer.

        Returns:
            FeedbackAnalysis with sentiment, topics, and summary.
        """
        response = self._client.beta.chat.completions.parse(
            model=MODEL,
            temperature=TEMPERATURE,
            max_tokens=MAX_TOKENS,
            messages=[
                {"role": "system", "content": SYSTEM_PROMPT},
                {"role": "user", "content": feedback_text},
            ],
            response_format=FeedbackAnalysis,
        )

        return response.choices[0].message.parsed
