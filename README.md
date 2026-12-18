# PROJECT REIMAGINE

PROJECT REIMAGINE is a starter project for an AI-assisted room redesign application. The implementation files are scaffolded for the upcoming build prompts.

## Project Structure

- `app.py` — Streamlit application entry point.
- `backend.py` — Shared application behaviour.
- `db.py` — SQLite database operations.
- `ai.py` — Gemini-compatible AI client.
- `api.py` — FastAPI REST endpoints.
- `docs/SRS.md` — Software requirements specification.
- `docs/BUILD_PROMPTS.md` — Ordered implementation prompts.

## Setup

Use Python 3.11 or later.

### 1. Check Python

```powershell
python -V
```

Confirm the output reports Python 3.11 or later.

### 2. Create a virtual environment

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```powershell
python -m pip install -r requirements.txt
```

The fixed dependencies are:

- `streamlit` — builds and runs the web interface.
- `openai` — provides the OpenAI-compatible client used to connect to Gemini.
- `fastapi` — provides the REST API framework.
- `uvicorn` — runs the FastAPI application server.
- `python-dotenv` — loads local environment variables from `.env`.
- SQLite — Python's standard-library `sqlite3` module provides local database support; no extra package is needed.

### 4. Configure the Gemini API key

Copy `.env.example` to `.env`, then add your Gemini API key to `.env` locally:

```text
GEMINI_API_KEY=your_key_here
```

Never commit `.env` or put a real API key in source files. The `.gitignore` file excludes `.env`.

### 5. Run the Streamlit app

Start it with:

```powershell
streamlit run app.py
```

### Demo flow

1. Open the Streamlit page.
2. Select **Load classroom innovation-lab sample**.
3. Review the room description, theme, and 500–2000 budget.
4. Select **Generate**.
5. Check the answer, source names, budget split, and saved chat history.

If Gemini or a tool is unavailable, the app shows a clear text-only fallback instead of exposing a key or raw error.

## Team Roles

- Team Lead and Frontend/Documentation
- AI/Prompt Engineer
- Backend, Database, and Testing
