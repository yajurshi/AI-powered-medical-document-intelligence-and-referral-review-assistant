# Architecture

## Current foundation

The initial version uses a small Python package under `src/medflow`, keeping UI, configuration, and external model access separate:

- `app.py`: Streamlit presentation layer; calls services and displays results.
- `config.py`: loads non-secret settings from environment and project `.env`.
- `services/gemini.py`: Gemini API boundary using Google's official `google-genai` SDK.
- `ingestion/`: future PDF loading, OCR, and document normalization.
- `retrieval/`: future chunking, BM25/vector indexing, hybrid ranking, and evidence selection.
- `evaluation/`: future extraction/retrieval/answer quality metrics and failure analysis.

## Planned request flow

1. Accept a synthetic referral or supporting PDF.
2. Extract text; detect when OCR is needed and retain page-level provenance.
3. Normalize extracted facts into a validated schema with source evidence.
4. Retrieve relevant passages with lexical BM25 and vector similarity.
5. Ask Gemini to draft a response grounded in retrieved evidence, with citations and uncertainty.
6. Validate the response schema and show evidence for human review.
7. Evaluate extraction, retrieval, groundedness, and failure cases against synthetic examples.

The app must not silently invent missing facts. Each extracted field and response claim should be traceable to document evidence. Uploaded clinical documents and identifiers are out of scope; use synthetic data only.

## Dependency direction

The UI may call application services. Services can call ingestion/retrieval and the Gemini integration. Core parsing, ranking, and evaluation should remain testable without Streamlit or a live model wherever practical. Network calls are isolated behind `services/`.
