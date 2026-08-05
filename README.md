# Job Application Tracker

A full-stack web application to track job applications — built with Django, Django REST Framework, and Bootstrap. Solves a problem I was living through directly: keeping track of applications, statuses, and follow-ups across multiple job boards.

![Dashboard Screenshot](Screenshot.png)

## Features

- User authentication (signup, login, logout) with per-user data isolation
- Full CRUD for job applications (create, view, edit, delete)
- Status tracking: Applied, Interview, Offer, Rejected
- Dashboard with summary stats (total applications, breakdown by status)
- REST API (Django REST Framework) alongside the template-based frontend
- Responsive, card-based UI with Bootstrap

## Tech Stack

- **Backend:** Django, Django REST Framework
- **Database:** SQLite (see note below)
- **Frontend:** Django templates, Bootstrap 5, Bootstrap Icons
- **Auth:** Django's built-in authentication system
- **Testing:** Selenium WebDriver, Pytest, Django Test Framework

## Architecture Notes

- **Dual access pattern:** The app exposes both a template-based UI (`/`, `/add/`, `/edit/<id>/`) and a REST API (`/api/applications/`) built on the same models. The API uses DRF's `ModelViewSet` with token/session authentication; the frontend uses Django forms and views directly. This was a deliberate choice to practice both patterns within one project.
- **Data isolation:** Every application is scoped to the logged-in user via `request.user` — both in the API's `get_queryset()` and the template views' `get_object_or_404(..., user=request.user)`. Verified this by testing with two separate user accounts.
- **Database choice:** SQLite was used for simplicity during development. Since Django's ORM abstracts the database layer, switching to PostgreSQL or MySQL for production would only require a config change in `settings.py`, not a rewrite.
- **Single-user model (no team/role features):** Kept intentionally simple — each user manages their own applications, no shared/admin roles beyond Django's built-in superuser for `/admin/`.

## Setup

```bash
git clone https://github.com/shravanilahode30/job-application-tracker.git
cd job-application-tracker
python -m venv venv
venv\Scripts\activate      # Windows
# source venv/bin/activate  # Mac/Linux

pip install -r requirements.txt

python manage.py makemigrations
python manage.py migrate
python manage.py createsuperuser   # optional, for /admin/ access

python manage.py runserver
```

Visit `http://127.0.0.1:8000/` and sign up for an account, or log in with your superuser credentials at `/admin/`.

## API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/api/applications/` | List current user's applications |
| POST | `/api/applications/` | Create a new application |
| GET | `/api/applications/<id>/` | Retrieve a specific application |
| PUT | `/api/applications/<id>/` | Update an application |
| DELETE | `/api/applications/<id>/` | Delete an application |

Authentication required for all endpoints (`/api-auth/login/` for browsable API login).

## What I'd add next

- Deployment to a live environment (Render/Railway)
- Filtering/search on the applications list
- Password reset flow
- Export applications to CSV

## Testing

This project includes a multi-layer automated test suite covering UI, CRUD, and API-level behavior.

### 1. Selenium UI Tests (`selenium_tests/`)
- **`test_login.py`** — valid and invalid login flow verification
- **`test_crud.py`** — end-to-end Add, Edit, and Delete application flows through the actual UI

Run with:
```bash
pytest selenium_tests/ -v
```
Requires the Django dev server running locally (`python manage.py runserver`) and Chrome installed.

### 2. Django REST Framework API Tests (`applications/tests.py`)
- Authentication enforcement (unauthenticated requests blocked)
- Per-user data isolation (users cannot view, edit, or delete other users' applications)
- Full CRUD coverage via the API
- Auto-assignment of the logged-in user on record creation

Run with:
```bash
python manage.py test applications
```
Uses Django's isolated test database — does not touch local development data.

**Tools used:** Selenium WebDriver, Pytest, Django's built-in test framework, DRF's `APIClient`
