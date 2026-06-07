# rewtest

A minimal Flask todo-list API used to test the **ReviewSentry** GitHub Action.

The code contains several **intentional** vulnerabilities so that ReviewSentry has something to find:

| Issue | Location |
|-------|----------|
| Hardcoded API key / password | `app.py` lines 8-9 |
| SQL injection (string-formatted query) | `GET /todos/search` in `app.py` |
| Missing input validation | `POST /todos` in `app.py` |
| Broad `except Exception` silencing errors | `GET /todos` in `app.py` |

## Endpoints

| Method | Path | Description |
|--------|------|-------------|
| GET | `/todos` | List all todos |
| POST | `/todos` | Create a todo (`{"title": "..."}`) |
| GET | `/todos/search?q=` | Search todos by title |
| DELETE | `/todos/<id>` | Delete a todo by id |

## Running locally

```bash
pip install -r requirements.txt
python app.py
```

The app starts on `http://localhost:5000` with a local SQLite database (`todos.db`).

