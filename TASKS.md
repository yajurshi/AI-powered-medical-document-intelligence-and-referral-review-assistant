# Tasks

## Foundation

- [x] Create Python package and project documentation.
- [x] Add secret-safe configuration and Gemini service wrapper.
- [x] Add Streamlit entry point and Gemini smoke-test script.
- [ ] Install declared dependencies in `.venv` and verify imports.
- [ ] Configure a local Gemini key and verify model access with an actual request.

## Document intelligence

- [ ] Define synthetic referral fixtures and a validated extraction schema.
- [ ] Implement PDF text extraction with page provenance.
- [ ] Add OCR fallback for scanned PDFs and document its runtime requirements.
- [ ] Extract structured referral fields with evidence spans and uncertainty.

## Retrieval and grounded responses

- [ ] Implement chunking with page/section provenance.
- [ ] Implement BM25 retrieval and a vector embedding path.
- [ ] Combine lexical and vector results with a measurable ranking strategy.
- [ ] Generate evidence-grounded summaries/review findings with citations.

## Quality and deployment

- [ ] Build an evaluation set using synthetic documents.
- [ ] Measure extraction accuracy, retrieval recall, citation support, and failure types.
- [ ] Add operational logging that excludes secrets and document contents by default.
- [ ] Document deployment configuration and health checks.
