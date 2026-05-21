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
