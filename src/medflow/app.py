"""Streamlit application entry point for MedFlow."""

import streamlit as st

from medflow.config import get_settings
from medflow.services.gemini import GeminiConfigurationError, generate_text


def main() -> None:
    st.set_page_config(page_title="MedFlow", page_icon="🩺", layout="wide")
    st.title("MedFlow")
    st.caption("Medical document intelligence and referral review assistant")
    st.info(
        "Starter workspace. Use synthetic documents only. Clinical outputs are "
        "decision support and require human review."
    )

    settings = get_settings()
    if settings.gemini_api_key:
        st.success(f"Gemini is configured (model: {settings.gemini_model}).")
    else:
        st.warning(
            "Gemini is not configured. Add GEMINI_API_KEY to the project .env "
            "file to enable live requests."
        )

    st.subheader("Connection smoke test")
    prompt = st.text_input(
        "Prompt", value="Reply with exactly: MedFlow Gemini connection works."
    )
    if st.button("Send test prompt", type="primary"):
        try:
            with st.spinner("Waiting for Gemini…"):
                answer = generate_text(prompt)
            st.write(answer)
        except GeminiConfigurationError as exc:
            st.error(str(exc))
        except Exception as exc:  # Show actionable error without leaking config.
            st.error(f"Gemini request failed ({type(exc).__name__}): {exc}")


if __name__ == "__main__":
    main()
