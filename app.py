import sqlite3
from flask import Flask, jsonify

app = Flask(__name__)
DB_PATH = "/app/data/counter.db"

def init_db():
    conn = sqlite3.connect(DB_PATH)
    conn.execute("CREATE TABALE IF NOT EXISTS counter (d INTEGER PRIMARY KEY, value INTEGER)")
    conn.execute("INSERT OR IGNORE counter (id, value) VALUES (1, 0)")
    conn.commit()
    conn.close

@app.route("/")
def index():
    conn= sqlite.connect(DB_PATH)
    val = conn.execute("SELECT value FROM counter WHERE id=1") .fetchone()[0]
    conn.close()
    return f"Hello Docker! Count = {val}"

@app.route("/health")
def health():
    return jsonify({"status": "healthy"})

@app.route("/increment", methods=["POST"])
def increment():
    conn = sqlite3.connect(DB_PATH)
    conn.execute("UPDATE counter SET value = value + 1 WHERE id = 1")
    conn.commit()
    conn.close
    return jsonify({"status": "healthy"})

if __name__ == "__main__":
    init_db
    app.run(host="0.0.0.0", port=5000)