# Task Manager API

A lightweight REST API for managing tasks, built with **Flask** and **SQLite**.
Built as a portfolio project to demonstrate REST API design, database interaction,
input validation, and automated testing.

## Features

- Full CRUD for tasks (create, read, update, delete)
- Filter tasks by status (`pending` / `done`)
- Input validation with clear JSON error responses
- Automated test suite (pytest)
- No external database server required — SQLite file-based storage

## Tech Stack

- **Python 3** / **Flask** — lightweight web framework, good fit for a small API
- **SQLite** — zero-config relational database, easy to inspect and reset locally
- **pytest** — automated testing with an isolated temp database per test run

## Design Decisions

- **Raw SQL over an ORM**: kept the database layer explicit with parameterized
  `sqlite3` queries rather than adding an ORM like SQLAlchemy. For a project this
  size it keeps the code transparent and makes the SQL injection prevention
  (parameterized queries, never string-formatted SQL) obvious and auditable.
- **Per-request DB connections via `flask.g`**: avoids sharing a single SQLite
  connection across requests, which is not thread-safe.
- **Status constrained at the schema level** (`CHECK (status IN ('pending','done'))`)
  as well as validated in the API layer, so bad data can't get in even from a
  direct DB write.
- **JSON error responses with proper HTTP status codes** (400 for bad input, 404 for
  missing resources, 405 for wrong methods) so the API is predictable to consume.

## Setup

```bash
git clone https://github.com/mofo98/task-manager-api.git
cd task-manager-api
pip install -r requirements.txt
python app.py
```

The API runs at `http://127.0.0.1:5000`. The SQLite database (`tasks.db`) is
created automatically on first run.

## Running Tests

```bash
pytest test_app.py -v
```

## API Reference

| Method | Endpoint            | Description                          |
|--------|----------------------|---------------------------------------|
| GET    | `/api/health`         | Health check                         |
| GET    | `/api/tasks`           | List all tasks (`?status=` optional) |
| GET    | `/api/tasks/<id>`      | Get a single task                    |
| POST   | `/api/tasks`           | Create a task                        |
| PUT    | `/api/tasks/<id>`      | Update a task                        |
| DELETE | `/api/tasks/<id>`      | Delete a task                        |

### Example: create a task

```bash
curl -X POST http://127.0.0.1:5000/api/tasks \
  -H "Content-Type: application/json" \
  -d '{"title": "JNRMAFIA", "description": "Masters at finding intelligent attitudes"}'
```

### Example: list only completed tasks

```bash
curl http://127.0.0.1:5000/api/tasks?status=done
```

## Possible Next Steps

- Add user authentication (JWT) so tasks belong to individual users
- Add pagination for `GET /api/tasks`
- Swap SQLite for PostgreSQL/MySQL for a production deployment
- Add M-Pesa Daraja API integration for a paid task/reminder feature

## Author

Benjamin Simiyu — [github.com/mofo98](https://github.com/mofo98)
