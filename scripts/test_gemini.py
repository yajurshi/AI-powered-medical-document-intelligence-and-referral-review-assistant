"""Send one minimal live request to the configured Gemini model."""

import sys

from medflow.config import get_settings
from medflow.services.gemini import GeminiConfigurationError, generate_text


def main() -> int:
    settings = get_settings()
    if not settings.gemini_api_key:
        print("Gemini test skipped: GEMINI_API_KEY is not configured in .env.")
        print("Copy .env.example to .env and add your key locally.")
        return 2

    print(f"Sending a minimal prompt to model {settings.gemini_model}…")
    try:
        answer = generate_text("Reply with exactly: MedFlow Gemini connection works.")
    except GeminiConfigurationError as exc:
        print(f"Gemini test failed: {exc}", file=sys.stderr)
        return 1
    except Exception as exc:
        print(f"Gemini request failed ({type(exc).__name__}): {exc}", file=sys.stderr)
        return 1

    print("Gemini response:")
    print(answer)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
