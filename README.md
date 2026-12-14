# Django Task Manager (Mini Project)

A simple **Django + SQLite** CRUD web app built to practice Python web development fundamentals for a fresher Python Developer role.

## Features
- Create, view, update, and delete tasks (CRUD)
- Task fields: title, description, priority, status, due date, created timestamp
- Filter tasks by status (All / Pending / Completed)
- Django Admin panel for managing tasks
- Server-side form validation
- SQLite database (Django ORM)

## Tech Stack
- Python, Django
- SQLite (via Django ORM / SQL)
- HTML, CSS, Django Templates

## How to Run
```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
python manage.py makemigrations
python manage.py migrate
python manage.py createsuperuser   # optional, for admin panel
python manage.py runserver
```
Open `http://127.0.0.1:8000` in your browser.  
Admin panel: `http://127.0.0.1:8000/admin/`

## What I practiced
- Django project/app structure, URL routing, views, templates
- Django ORM models and migrations (SQL/SQLite behind the scenes)
- CRUD operations and form handling (GET/POST, CSRF protection)
- Basic HTML/CSS page layout and Django template rendering
