from google.adk.models import Gemini
from google.genai import types


def build_gemini_model(model: str = "gemini-3.5-flash-lite") -> Gemini:
    """Create a Gemini model configured with automatic retries for transient API errors."""
    return Gemini(
        model=model,
        retry_options=types.HttpRetryOptions(
            attempts=6,
            initial_delay=2.0,
            max_delay=30.0,
            exp_base=2.0,
            jitter=1.0,
            http_status_codes=[429, 500, 503, 504],
        ),
    )
