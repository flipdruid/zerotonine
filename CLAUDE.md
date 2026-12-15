# ZeroToNine

Django app for tracking number entries (up to 4 digits) with **Straight** and **Ramble** amounts per **agent**, and for spotting duplicates before a draw.

## Working rules
- Deliver **one file at a time**, always with its full destination path (e.g. `zerotonine/core_apps/tracker/views.py`).
- **Ask before changing anything.** Explain the change first, then wait for approval.
- **Never bundle bug fixes with design changes.** Separate them.
- Keep explanations concise.

## Stack
- Django 4.2, PostgreSQL 17, Bootstrap 5 + crispy-forms, django-import-export, django-hashid-field (hashid primary keys), whitenoise
- Docker: `dev.yml` / `prod.yml` → services `zerotoninedb` (Postgres), `zerotoninedb-django-web` (Django/Gunicorn), `frontend-proxy` (Nginx, port 8001)
- Settings: `core/settings/{base,dev,prod}.py`; env files in `.envs/` (never commit or copy into images)

## Layout
- `core/` — settings, root `urls.py`, custom error handlers (400/403/404/500)
- `core_apps/tracker/` — `Entry` model and all tracker views
- `core_apps/users/` — custom `User` (hashid id, username/email login)
- `core_apps/templates/` — all templates (`tracker_*.html`, `base.html`, `inc/`)
- Admin at `/secret-superuser/` (used to import data via import-export)

## Data model: `Entry`
`number` (CharField, 4), `straight` (int), `ramble` (int), `agent` (CharField), `status` (bool, `False` = removed / soft delete), `created_at`, `updated_at`.
`normalized_number()` sorts the digits (521 → 125) and is used for unordered duplicates.

## Main views (`core_apps/tracker/urls.py`)
- Add entry, index/complete data grouped by first digit with totals (all / active / removed)
- Duplicates (same number), unordered duplicates (same digits in any order, Ramble > 0)
- No duplicates: active numbers that appear exactly once (exact match; 123 and 321 are different), grouped by first digit
- Agent-grouped details and totals (all / removed / above 10)
- Agent-grouped filters, active entries only (`status=True`): Straight > 5, Straight > 10, Ramble > 10 (strictly greater than)
- Toggle, remove and restore actions; edit views that return to the page they came from

## Common commands
See `note.txt`. Key ones:
```
docker compose -f dev.yml up --build -d --remove-orphans
docker compose -f dev.yml run --rm zerotoninedb-django-web python manage.py makemigrations
docker compose -f dev.yml run --rm zerotoninedb-django-web python manage.py migrate
```

## Status
Done:
- `views.py`: `AgentGroupedEntriesAbove10` uses `|` (Straight OR Ramble > 10)
- `users/models.py`: username validator fixed (`\Z`, instance in `validators`). **Run `makemigrations users` + `migrate`.**
- `.dockerignore`: `.envs/` excluded from images
- `note.txt`: commands match this project's services
- Feature: PerAgent filter pages Straight > 5, Straight > 10, Ramble > 10
  - Views: `AgentGroupedStraightAbove5`, `AgentGroupedStraightAbove10`, `AgentGroupedRambleAbove10` (reuse `AgentGroupedEntriesDetailsView`)
  - URLs: `agent-group-straight-above5/`, `agent-group-straight-above10/`, `agent-group-ramble-above10/`
  - Navbar: links under PerAgent
  - Template `tracker_agent_grouped_entries_detail.html`: title and row display use hard-coded `url_name` checks, so **any new agent-grouped page must be added to the title `if` and both row `if`s**
- Feature: No Duplicates page
  - View: `NoDuplicateNumberListView` (reuses `CompleteDataView` and `tracker_complete_data.html`, no template change)
  - URL: `no-duplicates/` (name `tracker_no_duplicate`); navbar link "NoDuplicates" after ActiveEntries
- `users/managers.py`: `create_user()` now returns `self._create_user(...)` (previously returned `None` and saved nothing)
- All of the above tested by Philip on his setup and working as intended.

On hold:
- Agent field on Add Entry (`tracker/forms.py`): fixed dropdown of existing agents only; can't add a new agent; empty on a fresh DB. Template expects `agent_datalist`, which no view supplies; stray debug `<pre>{{ agent_datalist }}</pre>` in `tracker_add_entry.html`. Data is imported through the admin for now.
- Owner: rotate `SECRET_KEY` and `POSTGRES_PASSWORD`.

Notes:
- Delivered files are full replacements. Apply related files as a set: `navbar.html` is on every page and links to new URL names, so it needs the matching `urls.py` and `views.py`.
- Agent grouping is exact-match, so keep agent names consistently spelled in imports.
- Test admin imports on a few rows first (hashid `id` column not yet tested).
