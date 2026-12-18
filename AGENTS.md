# AGENTS.md — Coding Agent Rules

## Purpose
These rules apply to every coding-agent task in PROJECT REIMAGINE. Follow this file before changing project files.

## Core rules
1. Keep code simple, readable, beginner-friendly, and in small functions.
2. Use Python 3.11+ with Streamlit, SQLite, FastAPI, and an OpenAI-compatible Python client.
3. The main files are `app.py`, `backend.py`, `db.py`, `ai.py`, and `api.py`.
4. Never put API keys or secrets in source code. Read `GEMINI_API_KEY` from `.env`.
5. Never include real personal data. Use sample or public information only.
6. Always use parameterised SQLite statements with `?` placeholders.
7. Do not create or change files outside the file list in the current build prompt.
8. Do not add packages or dependencies unless the active prompt has listed them.
9. Ask for permission before adding a package, framework, directory, or major design pattern.
10. Explain the plan and wait for the user's `yes` before implementation, even if a prompt appears to allow direct work.
11. After implementation, explain every change in plain, beginner-level language.
12. Provide exact test commands and describe what success looks like.
13. Do not make extra features beyond the MVP prompt or current task.
14. Prefer standard-library solutions where a package is not needed.
15. Add comments only when they explain a non-obvious decision in plain English.
16. Keep functions small and avoid clever or deeply nested code.
17. Reuse `backend.py` for application behaviour shared with `app.py` and `api.py`.
18. Validate user text before database writes or AI calls.
19. If `.env`, an API key, or an example secret is missing, stop and explain clearly; do not print any secret.
20. Before finishing, check that changed files compile and run, and report test results honestly.
21. Do not commit code, create branches, or push to GitHub unless the user asks.
22. Make no application-code changes while the team is only completing planning documents.

## Package policy
At the implementation stage, the initially expected packages are:
- `streamlit`
- `openai`
- `fastapi`
- `uvicorn`
- `python-dotenv`

Do not install or edit dependency files until a build prompt specifically lists that setup step. If another package becomes necessary, stop and ask before changing files or installing it.

## Security and SQL
- Store secrets in `.env`.
- Add `.env` to `.gitignore`.
- Never log API keys, prompts containing secrets, or database passwords.
- Use `sqlite3` with prepared statements.
- Do not use string concatenation to build SQL queries.
- Return safe, user-facing errors instead of raw stack traces.

## Documentation
- Use clear headings and short paragraphs.
- Keep README instructions usable on Windows and Streamlit Community Cloud.
- Commit messages must match the message given in the active prompt.

## Testing
- Test each small change before moving to the next prompt.
- Prefer one `python` command or one browser check for each feature.
- Record 5 AI evaluation results before feature freezing on Day 5.
