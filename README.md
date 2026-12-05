# MedFlow

MedFlow is an AI-powered medical document intelligence and referral review assistant. This repository is the initial, modular Python 3.11 starter; features will be implemented and evaluated in small, verifiable steps.

## Safety and data

- Use synthetic healthcare documents only during development.
- Treat generated content as decision support, not a diagnosis or a replacement for clinician review.
- Do not commit API keys, `.env`, patient data, uploads, or derived document data.

## Quick start

PowerShell:

```powershell
py -3.11 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
Copy-Item .env.example .env
```

Open `.env` in a local editor and set `GEMINI_API_KEY` to your key from Google AI Studio. Keep the key in `.env`; do not paste it into source code, commits, screenshots, or chat. `.env` is excluded by `.gitignore`.

Run the connection smoke test:

```powershell
$env:PYTHONPATH = "src"
python scripts/test_gemini.py
```

Run the Streamlit starter:

```powershell
$env:PYTHONPATH = "src"
streamlit run src/medflow/app.py
```

The model defaults to `gemini-3.8-flash`; set `GEMINI_MODEL` in `.env` to change it. A successful smoke test verifies model access for the configured key at that time. No live Gemini request is made automatically when starting the app.

## Repository layout

See [ARCHITECTURE.md](ARCHITECTURE.md) for package responsibilities and planned data flow. See [PROJECT_STATUS.md](PROJECT_STATUS.md) and [TASKS.md](TASKS.md) for the current milestone.
