# CodeQuest AI

CodeQuest AI is a full-stack Django MVP for an AI-powered, gamified Python learning platform. Beginners solve small 2D maze games by writing safe Python-like commands that control a robot.

## Tech Stack

- Backend: Django
- API: Django REST Framework
- Frontend: Django templates, HTML, CSS, JavaScript
- Game engine: Phaser.js
- Code editor: Monaco Editor
- Database: SQLite for development, PostgreSQL-ready through `DATABASE_URL`
- AI: Placeholder service for OpenAI or Gemini with local fallback hints
- DevOps: Docker, docker-compose, GitHub Actions
- Testing: Django unit tests

## Local Setup

1. Create an environment file:

```bash
cp .env.example .env
```

2. Build and run the app:

```bash
docker-compose up --build
```

3. Open the app:

```text
http://localhost:8000
```

4. Create an admin user when needed:

```bash
docker-compose exec web python manage.py createsuperuser
```

## Run Without Docker

```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
python manage.py migrate
python manage.py seed_levels
python manage.py runserver
```

## Tests

```bash
python manage.py test
```

## Safe Command Parser

The first version accepts only:

```python
move_up()
move_down()
move_left()
move_right()
collect_key()
open_door()
```

It rejects imports, file access, `eval`, `exec`, loops, unknown functions, arguments, attributes, and non-command Python syntax. The submitted code is parsed with Python `ast` but is never executed.

## Main Pages

- Landing page
- Register and login
- Dashboard
- Game level page
- Progress tracking
- AI tutor history
- Teacher/admin overview

## Project Structure

```text
codequest_ai/       Django project settings and URLs
accounts/           User profile and registration
learning/           Levels, attempts, badges, progress, seed data
games/              Safe parser, game simulation, Phaser API endpoints
ai_tutor/           Placeholder AI tutor service
templates/          Django templates
static/             CSS and JavaScript
tests/              Unit tests
```
