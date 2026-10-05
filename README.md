# Spendly: Personal Expense Tracker

**A lightweight full-stack web app for tracking where your money goes.**
Server-rendered Flask app with secure accounts and a clean, framework-free frontend.

![Python](https://img.shields.io/badge/Python-3776AB?logo=python&logoColor=white)
![Flask](https://img.shields.io/badge/Flask-000000?logo=flask&logoColor=white)
![SQLite](https://img.shields.io/badge/SQLite-003B57?logo=sqlite&logoColor=white)
![Status](https://img.shields.io/badge/status-in_progress-orange)

## Features

**Done**
- Account registration and login with salted password hashing (Werkzeug) and session management
- Input validation (unique email enforced at the database level, minimum password length)
- Landing, terms and privacy pages; responsive templates in vanilla CSS / JavaScript

**In progress**
- Add, edit and delete expenses with categories and dates
- Profile page
- Spending summaries and filters

## Tech stack

| Layer | Choice |
|---|---|
| Backend | Python, Flask 3 |
| Database | SQLite (`users`, `expenses` with foreign key + cascade delete) |
| Frontend | Jinja2 templates, vanilla CSS and JavaScript (no frameworks) |
| Testing | pytest, pytest-flask |

## Data model

```
users     (id, name, email UNIQUE, password_hash, created_at)
expenses  (id, user_id → users.id ON DELETE CASCADE, amount, category, date, description, created_at)
```

## Run it

```bash
python -m venv venv
# Windows: venv\Scripts\activate    Linux/Mac: source venv/bin/activate
pip install -r requirements.txt
python app.py                     # http://localhost:5001
```

Set `SECRET_KEY` as an environment variable for anything beyond local development.

## Project structure

```
app.py            Flask routes
database/db.py    SQLite connection + schema
templates/        Jinja2 pages
static/           CSS and JavaScript
```

Built with an AI-assisted workflow (Claude Code) for scaffolding and iteration.
