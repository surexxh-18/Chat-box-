# Python AI Chatbot (Google Gemini)

A terminal-based Python AI Chatbot powered by the Google Gemini API, featuring a username-based login, continuous conversation loop, and graceful exit handling.

## Project Structure

- `main.py` — Application entry point.
- `chatbot.py` — Login flow, Gemini chat session, continuous conversation loop, and exit banner.
- `config.py` — Secure environment variable loading and validation via `python-dotenv`.
- `.env` — Local environment variables (`GEMINI_API_KEY`, `GEMINI_MODEL`).
- `.env.example` — Example environment configuration template.
- `requirements.txt` — Python package dependencies.
- `.gitignore` — Excludes `.env` and cache files from version control.
- `test_chatbot.py` — Automated unit tests.

## Setup

1. Install dependencies (if not already installed):
   ```powershell
   pip install -r requirements.txt
   ```

2. Add your Google Gemini API key to `.env`:
   ```env
   GEMINI_API_KEY=your_actual_api_key
   GEMINI_MODEL=gemini-2.5-flash
   ```

## Run

```powershell
python main.py
```

## Run Tests

```powershell
python -m pytest -v
```

