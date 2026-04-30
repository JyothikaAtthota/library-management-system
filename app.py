from flask import Flask, render_template, request, redirect
import sqlite3
from datetime import datetime

app = Flask(__name__)

def db():
    return sqlite3.connect("library.db")

# ---------------- DASHBOARD ----------------
@app.route("/")
def dashboard():
    conn = db()
    cur = conn.cursor()

    # Total books
    cur.execute("SELECT COUNT(*) FROM books")
    books = cur.fetchone()[0]

    # Monthly data for graph
    cur.execute("""
    SELECT strftime('%m', created_at), COUNT(*)
    FROM books
    GROUP BY strftime('%m', created_at)
    """)
    
    data = cur.fetchall()

    months = [row[0] for row in data]
    counts = [row[1] for row in data]

    return render_template("dashboard.html",
                           books=books,
                           months=months,
                           counts=counts)

# ---------------- CATEGORIES ----------------
@app.route("/categories", methods=["GET", "POST"])
def categories():
    conn = db()
    cur = conn.cursor()

    if request.method == "POST":
        name = request.form["name"]
        cur.execute("INSERT INTO categories(name) VALUES(?)", (name,))
        conn.commit()

    cur.execute("SELECT * FROM categories")
    data = cur.fetchall()

    return render_template("categories.html", categories=data)

# ---------------- ADD BOOK ----------------
@app.route("/add", methods=["GET", "POST"])
def add():
    conn = db()
    cur = conn.cursor()

    if request.method == "POST":
        title = request.form["title"]
        author = request.form["author"]
        category_id = request.form["category_id"]

        cur.execute(
            "INSERT INTO books(title, author, category_id, created_at) VALUES (?,?,?,?)",
            (title, author, category_id, datetime.now())
        )
        conn.commit()
        return redirect("/books")

    cur.execute("SELECT * FROM categories")
    categories = cur.fetchall()

    return render_template("add_book.html", categories=categories)

# ---------------- VIEW BOOKS ----------------
@app.route("/books")
def books():
    conn = db()
    cur = conn.cursor()

    cur.execute("""
    SELECT books.id, books.title, books.author, categories.name
    FROM books
    LEFT JOIN categories ON books.category_id = categories.id
    """)
    
    data = cur.fetchall()
    return render_template("books.html", books=data)

# ---------------- MAIN ----------------
if __name__ == "__main__":
    conn = db()

    conn.execute("""
    CREATE TABLE IF NOT EXISTS categories(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT
    )
    """)

    conn.execute("""
    CREATE TABLE IF NOT EXISTS books(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        title TEXT,
        author TEXT,
        category_id INTEGER,
        created_at TEXT,
        FOREIGN KEY(category_id) REFERENCES categories(id)
    )
    """)

    conn.close()
    app.run(debug=True)