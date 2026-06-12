# CLAUDE.md

## Project overview
Spendly is a lightweight personal expense tracker built with Flask and SQLite.

## Architecture
spendly/
├── app.py              # All routes — single file, no blueprints
├── database/
│   └── db.py           # SQLite helpers: get_db(), init_db(), seed_db()
├── templates/
│   ├── base.html       # Shared layout — all templates must extend this
│   └── *.html          # One template per page
├── static/
│   ├── css/
│   │   ├── style.css       # Global styles
│   │   └── landing.css     # Landing-page-only styles
│   └── js/
│       └── main.js         # Vanilla JS only
└── requirements.txt

## Where things belong:
1. New routes → app.py only, no blueprints
2. DB logic → database/db.py only, never inline in routes
3. New pages → new .html file extending base.html
4. Page-specific styles → new .css file, not inline <style> tags

## Code style
1. Python: PEP 8, snake_case for all variables and functions
2. Templates: Jinja2 with url_for() for every internal link — never hardcode URLs
3. Route functions: one responsibility only — fetch data, render template, done
4. DB queries: always use parameterized queries (? placeholders) — never f-strings in SQL
5. Error handling: use abort() for HTTP errors, not bare return "error string"

## Tech constraints
1. Flask only — no FastAPI, no Django, no other web frameworks
2. SQLite only — no PostgreSQL, no SQLAlchemy ORM, no external DB
3. Vanilla JS only — no React, no jQuery, no npm packages
4. No new pip packages — work within requirements.txt as-is unless explicitly told otherwise
5. Python 3.10+ assumed — f-strings and match statements are fine

## Subagent Policy
1. Always use a builtin explore subagent for codebase exploration before implementing any new feature
2. Always use a subagent to verify test results after any implementation
3. When asked to plan, delegate codebase research to a subagent before presenting the plan
4. always use a builtin plan subagent in plan mode

## Commands
### Setup
python -m venv venv
source venv/bin/activate          # Windows: venv\Scripts\activate
pip install -r requirements.txt

### Run dev server (port 5001)
python app.py

### Run all tests
pytest

### Run a specific test file
pytest tests/test_foo.py

### Run a specific test by name
pytest -k "test_name"

### Run tests with output visible
pytest -s

## Implemented vs stub routes

| Route | Status |
|---|---| I
| `GET /` | Implemented - renders `landing.html` |
| `GET /register` | Implemented - renders `register.html` |
| `GET /login` | Implemented - renders `login.html` |
| `GET /logout` | Stub - Step 3 |
| `GET /profile` | Stub - Step 4 |
| `GET /expenses/add` | Stub - Step 7 |
| `GET /expenses/<id>/edit` | Stub - Step 8 |
| `GET /expenses/<id>/delete` | Stub - Step 9 |

** Do not implement a stub route unless the active task explicitly
targets that step. **

## Warnings and things to avoid
1. Never use raw string returns for stub routes once a step is implemented — always render a template
2. Never hardcode URLs in templates — always use url_for()
3. Never put DB logic in route functions — it belongs in database/db.py
4. Never install new packages mid-feature without flagging it — keep requirements.txt in sync
5. Never use JS frameworks — the frontend is intentionally vanilla
6. database/db.py is currently empty — do not assume helpers exist until the step that implements them
7. FK enforcement is manual — SQLite foreign keys are off by default; get_db() must run PRAGMA foreign_keys = ON on every connection
8. The app runs on port 5001, not the Flask default 5000 — don't change this


# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Commands

```bash
# Install deps (from expense-tracker/ with venv active)
pip install -r requirements.txt

# Run dev server (port 5001)
python app.py

# Run all tests
pytest

# Run single test file
pytest tests/test_auth.py

# Run single test
pytest tests/test_auth.py::test_register_success
```

Activate venv first: `venv\Scripts\activate` (Windows) or `source venv/bin/activate` (Unix).

## Architecture

**Stack:** Flask + SQLite (no ORM). Single `app.py` for all routes. `database/db.py` for all DB access.

**DB layer** (`database/db.py`) exposes three functions:
- `get_db()` — SQLite connection, `row_factory = sqlite3.Row`, foreign keys enabled
- `init_db()` — `CREATE TABLE IF NOT EXISTS` for all tables
- `seed_db()` — sample data for dev

**Templates** extend `base.html` (navbar, footer, font/CSS imports). Auth pages use `.auth-section` / `.auth-card` CSS classes. Use `{% if error %}` pattern to render `auth-error` div.

**Routes** (all in `app.py`):
- `GET /` → landing
- `GET/POST /register`, `/login` — auth
- `GET /logout` — session clear
- `GET /profile` — user profile
- `POST /expenses/add`, `POST /expenses/<id>/edit`, `POST /expenses/<id>/delete`

**Planned step order** (scaffold comments reference these):
1. DB setup (`database/db.py`)
2. Session config + `init_db()` call on startup
3. Auth routes (register/login/logout with password hashing)
4. Profile page
5–9. Expense CRUD

## CSS conventions

Design tokens in `:root` in `style.css`. Font: `--font-display` (DM Serif Display) for headings, `--font-body` (DM Sans) for everything else. Accent color `--accent: #1a472a` (dark green). Currency is ₹ (Indian rupee).
