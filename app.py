import sqlite3
from flask import Flask, request, jsonify

app = Flask(__name__)

# --- INTENTIONAL ISSUE: hardcoded credentials ---
API_KEY = "sk-prod-abc123supersecret9999"
DB_PASSWORD = "admin1234!"
# ------------------------------------------------

DATABASE = "todos.db"


def get_db():
    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    conn = get_db()
    conn.execute(
        """CREATE TABLE IF NOT EXISTS todos (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            done INTEGER DEFAULT 0
        )"""
    )
    conn.commit()
    conn.close()


# GET /todos — list all todos
@app.route("/todos", methods=["GET"])
def get_todos():
    # INTENTIONAL ISSUE: overly broad exception handler silences all errors
    try:
        conn = get_db()
        todos = conn.execute("SELECT * FROM todos").fetchall()
        conn.close()
        return jsonify([dict(row) for row in todos])
    except Exception:
        return jsonify([])


# POST /todos — create a new todo
@app.route("/todos", methods=["POST"])
def create_todo():
    # INTENTIONAL ISSUE: no input validation — title can be None, empty, or any type
    data = request.get_json()
    title = data.get("title")

    conn = get_db()
    conn.execute("INSERT INTO todos (title) VALUES (?)", (title,))
    conn.commit()
    conn.close()
    return jsonify({"message": "Todo created", "title": title}), 201


# GET /todos/search?q=... — search todos by title
@app.route("/todos/search", methods=["GET"])
def search_todos():
    query = request.args.get("q", "")

    # INTENTIONAL ISSUE: SQL injection via string formatting
    sql = f"SELECT * FROM todos WHERE title LIKE '%{query}%'"
    conn = get_db()
    results = conn.execute(sql).fetchall()
    conn.close()
    return jsonify([dict(row) for row in results])


# DELETE /todos/<id> — delete a todo by id
@app.route("/todos/<int:todo_id>", methods=["DELETE"])
def delete_todo(todo_id):
    conn = get_db()
    conn.execute("DELETE FROM todos WHERE id = ?", (todo_id,))
    conn.commit()
    conn.close()
    return jsonify({"message": f"Todo {todo_id} deleted"})


if __name__ == "__main__":
    init_db()
    app.run(debug=True)
