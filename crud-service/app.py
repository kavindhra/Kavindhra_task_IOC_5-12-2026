from flask import Flask, request, jsonify
import sqlite3
import os

app = Flask(__name__)
DB_PATH = "/app/data/items.db"

def get_connection():
    connection = sqlite3.connect(DB_PATH)
    connection.row_factory = sqlite3.Row
    return connection

def initialize_database():
    os.makedirs(os.path.dirname(DB_PATH), exist_ok=True)
    with get_connection() as connection:
        connection.execute(
            """CREATE TABLE IF NOT EXISTS items (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                description TEXT NOT NULL DEFAULT ''
            )"""
        )

@app.get("/")
def home():
    return jsonify({
        "message": "CRUD service is running",
        "operations": {
            "GET": "/api/items",
            "POST": "/api/items",
            "PUT": "/api/items/<id>",
            "DELETE": "/api/items/<id>"
        }
    })

# READ: return all records
@app.get("/api/items")
def get_items():
    with get_connection() as connection:
        rows = connection.execute("SELECT * FROM items ORDER BY id").fetchall()
    return jsonify([dict(row) for row in rows])

# CREATE: add one record
@app.post("/api/items")
def create_item():
    data = request.get_json(silent=True) or {}
    name = data.get("name", "").strip()
    description = data.get("description", "").strip()

    if not name:
        return jsonify({"error": "name is required"}), 400

    with get_connection() as connection:
        cursor = connection.execute(
            "INSERT INTO items (name, description) VALUES (?, ?)",
            (name, description)
        )
        item_id = cursor.lastrowid

    return jsonify({
        "id": item_id,
        "name": name,
        "description": description
    }), 201

# UPDATE: edit an existing record
@app.put("/api/items/<int:item_id>")
def update_item(item_id):
    data = request.get_json(silent=True) or {}
    name = data.get("name", "").strip()
    description = data.get("description", "").strip()

    if not name:
        return jsonify({"error": "name is required"}), 400

    with get_connection() as connection:
        cursor = connection.execute(
            "UPDATE items SET name = ?, description = ? WHERE id = ?",
            (name, description, item_id)
        )

    if cursor.rowcount == 0:
        return jsonify({"error": "item not found"}), 404

    return jsonify({
        "id": item_id,
        "name": name,
        "description": description
    })

# DELETE: remove a record
@app.delete("/api/items/<int:item_id>")
def delete_item(item_id):
    with get_connection() as connection:
        cursor = connection.execute(
            "DELETE FROM items WHERE id = ?", (item_id,)
        )

    if cursor.rowcount == 0:
        return jsonify({"error": "item not found"}), 404

    return jsonify({"message": "item deleted", "id": item_id})

if __name__ == "__main__":
    initialize_database()
    app.run(host="0.0.0.0", port=5000)
