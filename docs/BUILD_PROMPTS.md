# PROJECT REIMAGINE — Ordered Build Prompts

Use these prompts with the coding agent one at a time. Before a prompt is implemented, the agent must explain a short plan and wait for `yes`. MVP prompts are marked **[MVP]** and should be completed first if the team falls behind.

### Prompt 1 – Project setup and README outline **[MVP]**  (Day 2, owner: Team Lead & Frontend/Documentation)
Goal: Create the basic GitHub project structure, README outline, `.gitignore`, `.env.example`, and empty fixed implementation files.
Files: `README.md`, `.gitignore`, `.env.example`, `app.py`, `backend.py`, `db.py`, `ai.py`, `api.py`, `requirements.txt`
Rules: follow `AGENTS.md`; no new packages unless listed; keep code simple
First: explain your plan and wait for my "yes"
After: explain every change line by line, and tell me exactly how to test it
Test: The project opens in VS Code, README explains setup, `.env` is ignored, and required fixed files exist.
Commit message: "chore: create project structure and setup documentation"

### Prompt 2 – Install fixed dependencies **[MVP]**  (Day 2, owner: Backend & Database / Testing)
Goal: Add the fixed workshop dependencies and show a clean Python environment setup.
Files: `requirements.txt`, `README.md`
Rules: follow `AGENTS.md`; use only `streamlit`, `openai`, `fastapi`, `uvicorn`, `python-dotenv`, and SQLite standard library; keep code simple
First: explain your plan and wait for my "yes"
After: explain every dependency and how to test installation
Test: `pip install -r requirements.txt` completes without errors and `python -V` reports 3.11 or later.
Commit message: "chore: add fixed Python dependencies"

### Prompt 3 – Add environment-key template **[MVP]**  (Day 2, owner: AI/Prompt Engineer)
Goal: Add a safe `.env.example` and startup-key loading code in `ai.py`.
Files: `ai.py`, `.env.example`, `.gitignore`
Rules: follow `AGENTS.md`; never put a real key in code or output; keep code simple
First: explain your plan and wait for my "yes"
After: explain key loading, missing-key handling, and every secret-safety change
Test: A missing key gives a clear message; a key is never printed in terminal or source.
Commit message: "feat: add safe Gemini environment configuration"

### Prompt 4 – Create Gemini-compatible AI check **[MVP]**  (Day 2, owner: AI/Prompt Engineer)
Goal: Implement one small function in `ai.py` that sends a text prompt to Gemini through an OpenAI-compatible client and returns the reply.
Files: `ai.py`
Rules: follow `AGENTS.md`; use only the fixed client package; keep code simple
First: explain your plan and wait for my "yes"
After: explain the client setup, request, response extraction, and test steps
Test: With a valid demo key and internet, a one-line Python call returns a short text reply.
Commit message: "feat: connect OpenAI-compatible client to Gemini"

### Prompt 5 – Add the full system prompt **[MVP]**  (Day 2, owner: AI/Prompt Engineer)
Goal: Store the complete PROJECT REIMAGINE system prompt in `ai.py` and apply it to AI calls.
Files: `ai.py`
Rules: follow `AGENTS.md`; do not change prompt requirements or add extra instructions outside prompt logic; keep code simple
First: explain your plan and wait for my "yes"
After: explain every system-prompt rule and test response behavior
Test: An off-topic question receives a room-design refusal and a prompt-injection test does not reveal instructions or secrets.
Commit message: "feat: add PROJECT REIMAGINE system prompt"

### Prompt 6 – Build the basic Streamlit shell **[MVP]**  (Day 2, owner: Team Lead & Frontend/Documentation)
Goal: Create a runnable Streamlit page with title, description, theme options, budget fields, and a Generate button.
Files: `app.py`
Rules: follow `AGENTS.md`; do not add extra packages; keep code simple
First: explain your plan and wait for my "yes"
After: explain each Streamlit widget and its test behavior
Test: `streamlit run app.py` opens the page and Generate shows placeholder text or a clear unconnected-state message.
Commit message: "feat: create basic Streamlit redesign screen"

### Prompt 7 – Create backend orchestration **[MVP]**  (Day 3, owner: Backend & Database / Testing)
Goal: Add simple validation and a `generate_room_plan` function in `backend.py` that calls `ai.py`.
Files: `backend.py`, `ai.py`, `app.py`
Rules: follow `AGENTS.md`; validate fields and reuse AI function; keep code simple
First: explain your plan and wait for my "yes"
After: explain validation, call flow, result handling, and UI update
Test: Valid inputs produce AI text; missing fields or invalid budget show a clear message and no AI call.
Commit message: "feat: connect Streamlit to backend AI flow"

### Prompt 8 – Create SQLite schema **[MVP]**  (Day 4, owner: Backend & Database / Testing)
Goal: Implement database connection and the SRS tables in `db.py` using parameterised SQL only.
Files: `db.py`
Rules: follow `AGENTS.md`; use `sqlite3`, `?`, and readable setup functions; keep code simple
First: explain your plan and wait for my "yes"
After: explain each table, key relationship, and SQL safety choice
Test: Running `init_db()` creates all five tables and a second run does not create duplicate tables.
Commit message: "feat: create SQLite database schema"

### Prompt 9 – Add sample database helpers **[MVP]**  (Day 4, owner: Backend & Database / Testing)
Goal: Add functions to insert a sample user and create, read, and close chat sessions.
Files: `db.py`, `backend.py`
Rules: follow `AGENTS.md`; parameterise every SQL value; keep code simple
First: explain your plan and wait for my "yes"
After: explain each helper and why placeholders prevent unsafe SQL
Test: A Python check inserts and reads one sample session without SQL errors.
Commit message: "feat: add SQLite session helpers"

### Prompt 10 – Save chat history **[MVP]**  (Day 4, owner: Backend & Database / Testing)
Goal: Save user prompts and AI replies to SQLite and display saved messages on refresh.
Files: `db.py`, `backend.py`, `app.py`
Rules: follow `AGENTS.md`; do not store uploaded image bytes or personal data; keep code simple
First: explain your plan and wait for my "yes"
After: explain message write/read flow and Streamlit refresh behavior
Test: Generate one plan, refresh the page or rerun it, and see the saved user and assistant messages.
Commit message: "feat: save and display chat history"

### Prompt 11 – Add local RAG documents and chunking **[MVP]**  (Day 3, owner: AI/Prompt Engineer)
Goal: Add synthetic/public design documents and implement simple text chunking and keyword retrieval in `backend.py`.
Files: `documents/sample_interior_guidelines.txt`, `documents/room_design_reference.txt`, `documents/budget_guide.txt`, `documents/design_themes.txt`, `backend.py`
Rules: follow `AGENTS.md`; no paid services or embeddings package; keep code simple
First: explain your plan and wait for my "yes"
After: explain chunk format, retrieval score, source names, and test query
Test: A known budget question retrieves the budget document chunk instead of an unrelated chunk.
Commit message: "feat: add local documents and simple RAG retrieval"

### Prompt 12 – Connect RAG to the AI answer **[MVP]**  (Day 3, owner: AI/Prompt Engineer)
Goal: Send the top retrieved document chunks to Gemini and instruct the answer to name the source.
Files: `backend.py`, `ai.py`, `app.py`
Rules: follow `AGENTS.md`; preserve source labels and refuse guessing if context is empty; keep code simple
First: explain your plan and wait for my "yes"
After: explain the RAG context block, citation behavior, and test output
Test: The two document evaluation questions are answered correctly and show source document names.
Commit message: "feat: ground AI responses in local RAG documents"

### Prompt 13 – Add the remaining AI evaluation checks **[MVP]**  (Day 3, owner: AI/Prompt Engineer)
Goal: Create a repeatable text check for off-topic, prompt-injection, and tool-use evaluation inputs.
Files: `docs/AI_EVALUATION.md`, `backend.py`, `ai.py`
Rules: follow `AGENTS.md`; keep checks small and based on public or synthetic data
First: explain your plan and wait for my "yes"
After: explain the 5-case test record and how to run it
Test: Document, off-topic, injection, and tool-result cases each match the SRS expected behavior.
Commit message: "test: add five AI evaluation scenarios"

### Prompt 14 – Implement the redesign tool **[MVP]**  (Day 5, owner: AI/Prompt Engineer)
Goal: Add the normal Python function `create_room_redesign_plan` that validates inputs and returns a structured plan.
Files: `backend.py`
Rules: follow `AGENTS.md`; no external service and no extra packages; keep code simple
First: explain your plan and wait for my "yes"
After: explain inputs, output structure, budget math, and validation
Test: Calling it with a 500–2000 budget and Futuristic theme returns a JSON-compatible dictionary with category totals.
Commit message: "feat: add the room redesign planning tool"

### Prompt 15 – Let the AI select the tool **[MVP]**  (Day 5, owner: AI/Prompt Engineer)
Goal: Add tool schema and tool-call handling so the Gemini-compatible client can choose `create_room_redesign_plan`.
Files: `ai.py`, `backend.py`
Rules: follow `AGENTS.md`; call the tool once for a redesign request and show a clear fallback if unavailable
First: explain your plan and wait for my "yes"
After: explain tool schema, argument conversion, tool result, and text-only fallback
Test: The classroom innovation-lab prompt produces `tool_used=true` and a structured budget split.
Commit message: "feat: enable AI-selected redesign tool"

### Prompt 16 – Add FastAPI health and redesign endpoints **[MVP]**  (Day 5, owner: Backend & Database / Testing)
Goal: Create `/health` and `/redesign` endpoints that reuse `backend.py`.
Files: `api.py`, `backend.py`
Rules: follow `AGENTS.md`; validate request JSON and do not expose secrets or stack traces
First: explain your plan and wait for my "yes"
After: explain routing, status codes, request models, and backend reuse
Test: `/health` returns 200; valid `/redesign` JSON returns 200 or a documented 503 when Gemini is unavailable.
Commit message: "feat: add health and redesign REST endpoints"

### Prompt 17 – Add FastAPI history endpoints **[MVP]**  (Day 5, owner: Backend & Database / Testing)
Goal: Add `/sessions` and `/sessions/{session_id}/messages`, both reusing SQLite helpers.
Files: `api.py`, `db.py`
Rules: follow `AGENTS.md`; use parameterised SQL and return 404 for missing sessions
First: explain your plan and wait for my "yes"
After: explain endpoint flow, response format, and missing-ID handling
Test: The endpoints list saved sessions and return messages or 404 correctly.
Commit message: "feat: add REST session history endpoints"

### Prompt 18 – Improve API and AI error handling **[MVP]**  (Day 5, owner: Backend & Database / Testing)
Goal: Handle missing key, invalid key, busy Gemini, database failure, timeout, and malformed tool input with safe messages.
Files: `ai.py`, `backend.py`, `db.py`, `api.py`, `app.py`
Rules: follow `AGENTS.md`; never display secrets or raw traces; keep code simple
First: explain your plan and wait for my "yes"
After: explain every failure branch and which message the user sees
Test: Remove the key and verify a setup error; simulate or wait for a busy service and verify retry/text fallback.
Commit message: "fix: add safe AI and database error handling"

### Prompt 19 – Polish Streamlit layout and demo **[MVP]**  (Day 5, owner: Team Lead & Frontend/Documentation)
Goal: Improve labels, spacing, sample classroom prompt, source display, history section, and text-only fallback notice.
Files: `app.py`, `README.md`
Rules: follow `AGENTS.md`; no extra packages or features; keep code simple
First: explain your plan and wait for my "yes"
After: explain every visual change and test flow
Test: The classroom sample can be loaded and produces a readable layout, shopping brief, sources, and budget split.
Commit message: "style: polish Streamlit demo and fallback display"

### Prompt 20 – Prepare deployment configuration **[MVP]**  (Day 5, owner: Team Lead & Frontend/Documentation)
Goal: Complete Streamlit deployment instructions and any repository configuration needed to run `app.py` on Community Cloud.
Files: `README.md`, `.gitignore`, `requirements.txt`, `.streamlit/config.toml`
Rules: follow `AGENTS.md`; do not store a key in repository; keep code simple
First: explain your plan and wait for my "yes"
After: explain setup, secret configuration, entry point, and deployment test
Test: Streamlit Community Cloud can install dependencies and open the app without a repository key.
Commit message: "docs: prepare Streamlit Community Cloud deployment"

### Prompt 21 – Complete README and demo evidence
Goal: Add architecture summary, run commands, Windows setup, team roles, 5-evaluation results, API examples, and screenshots.
Files: `README.md`, `docs/screenshots/*.png`
Rules: follow `AGENTS.md`; show no secrets and use public or synthetic sample images
First: explain your plan and wait for my "yes"
After: explain each README section and what the screenshots prove
Test: A teammate can run and demo the app from the README alone.
Commit message: "docs: complete README and demo screenshots"

### Prompt 22 – Final code, security, and SQL review **[MVP]**  (Day 6, owner: Backend & Database / Testing)
Goal: Review every file for exposed keys, unsafe SQL, invalid types, unused code, and MVP requirement coverage.
Files: `app.py`, `backend.py`, `db.py`, `ai.py`, `api.py`, `README.md`, `.gitignore`, `.env.example`
Rules: follow `AGENTS.md`; only fix confirmed review findings and do not add scope
First: explain your plan and wait for my "yes"
After: explain each finding, fix, test command, and unresolved limitation
Test: GitHub secret scan finds no key; all SQL uses `?`; app, API, RAG, tool, and history smoke tests pass or have a documented fallback.
Commit message: "chore: complete final security and MVP review"

### Prompt 23 – Prepare Day 6 quiz and demo script
Goal: Add a 5-minute classroom demo script, each member's code segment, one quiz question, and expected evaluation answers.
Files: `docs/DEMO_SCRIPT.md`, `README.md`
Rules: follow `AGENTS.md`; use public or synthetic demo data; keep the script beginner-friendly
First: explain your plan and wait for my "yes"
After: explain the demo flow, role explanations, and how to restore the sample state
Test: The team can perform the demo in under 5 minutes and each member explains one code section.
Commit message: "docs: add Day 6 quiz and demo script"

## MVP Completion Rule
Complete prompts 1–20 and 22 before final feature freeze. Prompt 21 is completed from evidence and Prompt 23 is Day 6 presentation preparation. If time is short, do not add new features, alternate databases, payment services, real vision APIs, or complex user authentication.
