# Spec: Login and Logout

## Overview
This feature implements Step 3 of the Spendly roadmap: real authentication for
existing users. It replaces the GET-only `/login` stub with a working
GET/POST route that verifies email + password against the `users` table and
starts a session, and replaces the `/logout` stub with a route that clears
the session and redirects to the landing page. This builds directly on the
registration feature (Step 2's `create_user` / `session["user_id"]` pattern).

## Depends on
- Step 1 — Database setup (`users` table, `get_db()`)
- Step 2 — Registration (`create_user`, password hashing, session pattern,
  `.auth-section` / `.auth-card` CSS, `auth-error` template pattern)

## Routes
- `GET /login` — render login form — public (already implemented, no change)
- `POST /login` — verify credentials, set `session["user_id"]`, redirect to
  profile (or landing if profile not yet implemented) — public
- `GET /logout` — clear session, redirect to landing — logged-in

## Database changes
No database changes. `users` table already has `email` and `password_hash`
columns (`database/db.py`). Need one new read helper:
- `get_user_by_email(email)` in `database/db.py` — `SELECT * FROM users WHERE email = ?`,
  returns `sqlite3.Row` or `None`.

## Templates
- **Create:** none
- **Modify:** `templates/login.html` — change `<form method="POST" action="/login">`
  to `<form method="POST" action="{{ url_for('login') }}">` (currently
  hardcoded, violates url_for() rule)

## Files to change
- `app.py` — update `login()` to handle POST, add `logout()` logic
- `database/db.py` — add `get_user_by_email(email)`
- `templates/login.html` — fix hardcoded form action

## Files to create
None.

## New dependencies
No new dependencies. Uses `werkzeug.security.check_password_hash`
(`generate_password_hash` already imported elsewhere in the project).

## Rules for implementation
- No SQLAlchemy or ORMs
- Parameterised queries only (`?` placeholders)
- Passwords verified with `werkzeug.security.check_password_hash` — never
  compare raw strings
- Use CSS variables — never hardcode hex values
- All templates extend `base.html`
- DB logic lives only in `database/db.py`, never inline in `app.py`
- On invalid login, re-render `login.html` with `error=...`, same pattern
  registration uses — never a bare string return
- `/logout` must be reachable whether or not a session exists (clearing an
  empty session is a no-op, not an error)

## Definition of done
- [ ] Visiting `/login` and submitting a registered user's correct
      email/password redirects away from `/login` and sets a session
- [ ] Submitting a wrong password re-renders `login.html` with an error
      message, password field cleared
- [ ] Submitting an email that doesn't exist re-renders `login.html` with an
      error message (does not reveal whether the email exists)
- [ ] Visiting `/logout` while logged in clears the session and redirects to
      `/`
- [ ] Visiting `/logout` while logged out does not error, redirects to `/`
- [ ] After logout, navigating back to a logged-in-only page (once those
      exist) requires login again
- [ ] `templates/login.html` form posts via `url_for('login')`, not a
      hardcoded `/login` string
