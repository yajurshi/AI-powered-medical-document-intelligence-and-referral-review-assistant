"""Gemini integration using Google's official google-genai SDK."""

from google import genai

from medflow.config import get_settings


class GeminiConfigurationError(RuntimeError):
    """Raised when Gemini cannot be configured safely."""


def generate_text(prompt: str) -> str:
    """Send a prompt to configured Gemini and return the generated text.

    This function deliberately does not print or otherwise expose the API key.
    """

    settings = get_settings()
    if not settings.gemini_api_key:
        raise GeminiConfigurationError(
            "GEMINI_API_KEY is not set. Add it to the project .env file."
        )
    if not prompt.strip():
        raise ValueError("Prompt must not be empty.")

    client = genai.Client(api_key=settings.gemini_api_key)
    response = client.models.generate_content(
        model=settings.gemini_model,
        contents=prompt,
    )
    return response.text or ""
