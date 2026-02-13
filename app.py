from flask import Flask, render_template, request
import sqlite3

app = Flask(__name__)

# Database Initialize
def init_db():
    conn = sqlite3.connect("database.db")
    conn.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            email TEXT NOT NULL UNIQUE
        )
    """)
    conn.close()

# Home Page
@app.route("/")
def home():
    return render_template("index.html")

# Form Submit
@app.route("/submit", methods=["POST"])
def submit():
    name = request.form["name"]
    email = request.form["email"]

    conn = sqlite3.connect("database.db")
    cursor = conn.cursor()

    try:
        cursor.execute("INSERT INTO users (name, email) VALUES (?, ?)", (name, email))
        conn.commit()
        message = "✅ Data Added Successfully!"
        status = "success"
    except sqlite3.IntegrityError:
        message = "❌ Duplicate Email Found! Data Not Added."
        status = "error"

    conn.close()
    return render_template("success.html", message=message, status=status)

if __name__ == "__main__":
    init_db()
    app.run(debug=True)
