# Spec: Registration

## Overview
Adds working user registration to Spendly. Currently `GET /register` only renders the form — there is no `POST` handler, so submitting the form does nothing. This step wires the form to create a real user row (hashed password, validated input, duplicate-email handling) and starts a logged-in session, matching the auth flow described in the roadmap (Step 3: auth routes).

## Depends on
Step 1 (database setup) — `users` table and `get_db()`/`init_db()` already implemented in `database/db.py`.

## Routes
- `POST /register` — create a new user account — public
  - On success: create user, set session, redirect to `/profile` (stub render acceptable since Step 4 not yet implemented — redirect target stays `/profile` per roadmap, response will just hit the existing stub)
  - On validation/duplicate-email error: re-render `register.html` with `error` set, form values preserved is optional
- `GET /register` — unchanged, already implemented

No other new routes.

## Database changes
None. `users` table already has `name`, `email` (UNIQUE), `password_hash`, `created_at` — sufficient for registration. Verified against `database/db.py`.

Add one new function to `database/db.py`:
- `create_user(name, email, password_hash)` — inserts a row into `users` via parameterized query, returns new user id. Raises `sqlite3.IntegrityError` on duplicate email — caught in the route.

## Templates
- **Create:** none
- **Modify:** `templates/register.html` — change `action="/register"` to `action="{{ url_for('register') }}"` (hardcoded URL violates CLAUDE.md rule)

## Files to change
- `app.py` — change `register` route to accept `GET` and `POST`; on `POST`, validate input, hash password, call `create_user`, set session, redirect
- `database/db.py` — add `create_user(name, email, password_hash)`
- `templates/register.html` — fix hardcoded form action

## Files to create
None.

## New dependencies
No new dependencies. Uses `werkzeug.security.generate_password_hash` (already used in `seed_db()`).

## Rules for implementation
- No SQLAlchemy or ORMs
- Parameterized queries only (`?` placeholders) — never f-strings in SQL
- Passwords hashed with `werkzeug.security.generate_password_hash`
- Use CSS variables — never hardcode hex values
- All templates extend `base.html`
- DB logic lives only in `database/db.py`, never inline in `app.py`
- Validate required fields (name, email, password) and minimum password length (8 chars per placeholder text) before hitting the DB
- On duplicate email (`sqlite3.IntegrityError`), show `error = "Email already registered"` via existing `{% if error %}` template pattern — do not let the exception propagate
- Use `abort()` for unexpected HTTP errors, not bare string returns
- Do not touch `/logout`, `/profile`, or any `/expenses/*` stub routes — out of scope for this step

## Definition of done
- [ ] Submitting `/register` with valid name/email/password creates a row in `users` with a hashed (not plaintext) password
- [ ] Submitting `/register` with an email already in `users` (e.g. `demo@spendly.com`) shows an error on the page instead of crashing or creating a duplicate row
- [ ] Submitting `/register` with a missing field or password under 8 characters shows an error and does not create a user
- [ ] After successful registration, the session contains the new user's id (verify via redirect to `/profile` not bouncing back to login)
- [ ] `register.html` form posts to `{{ url_for('register') }}`, no hardcoded URLs
- [ ] `app.py` register route contains no raw SQL — only calls into `database/db.py`
- [ ] App starts on port 5001 with no errors after the change
