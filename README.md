# FastAPI + SQLAlchemy 2.0 Example

A modern async FastAPI application demonstrating best practices with SQLAlchemy 2.0 and PostgreSQL.

## Features

- ✨ FastAPI with async/await support
- 🗄️ SQLAlchemy 2.0 with async engine
- 🐘 PostgreSQL 17 via Docker Compose
- 🚀 Simple CRUD API for user management
- 📦 Dependency management with `uv`

## Requirements

- Python 3.13+
- Docker & Docker Compose
- [uv](https://github.com/astral-sh/uv)

## Quick Start

1. **Start the database:**
```bash
docker compose up --wait db
```

2. **Run the application:**
```bash
uv run -m src
```

Interactive API documentation: `http://localhost:8000/docs`

## API Endpoints

- `POST /users` - Create a new user
- `GET /users` - List all users
- `GET /users/{user_id}` - Get a specific user
- `PATCH /users/{user_id}` - Update a user
- `DELETE /users/{user_id}` - Delete a user

## Database Configuration

The PostgreSQL database runs on port 5432 with default credentials:
- **User:** postgres
- **Password:** postgres (override with `POSTGRES_PASSWORD` env var)

## Project Structure

```
src/
├── __main__.py      # Application entry point
├── app.py           # FastAPI app and routes
├── database.py      # Database configuration
├── dependencies.py  # FastAPI dependencies
├── models.py        # SQLAlchemy models
├── repository.py    # Data access layer
└── schemas.py       # Pydantic schemas
```
