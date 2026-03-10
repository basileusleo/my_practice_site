from flask import Flask, request, redirect
import sqlite3
import os

app = Flask(__name__)

def init_db():
    conn = sqlite3.connect("site.db")
    cur = conn.cursor()

    cur.execute("CREATE TABLE IF NOT EXISTS users (id INTEGER PRIMARY KEY, username TEXT, password TEXT)")
    cur.execute("CREATE TABLE IF NOT EXISTS posts (id INTEGER PRIMARY KEY, title TEXT, content TEXT)")

    cur.execute("INSERT INTO users(username,password) VALUES('admin','1234')")
    conn.commit()
    conn.close()

@app.route("/")
def home():
    conn = sqlite3.connect("site.db")
    cur = conn.cursor()
    posts = cur.execute("SELECT title,content FROM posts").fetchall()

    html = "<h1>My Super Simple Site</h1>"
    html += "<a href='/login'>Login</a> | <a href='/write'>Write Post</a><hr>"

    for p in posts:
        html += f"<h3>{p[0]}</h3><p>{p[1]}</p>"

    return html


@app.route("/login", methods=["GET","POST"])
def login():
    if request.method == "GET":
        return """
        <h2>Login</h2>
        <form method='post'>
        username: <input name='username'><br>
        password: <input name='password'><br>
        <input type='submit'>
        </form>
        """

    username = request.form["username"]
    password = request.form["password"]

    conn = sqlite3.connect("site.db")
    cur = conn.cursor()

    query = f"SELECT * FROM users WHERE username='{username}' AND password='{password}'"
    result = cur.execute(query).fetchone()

    if result:
        return "Login success!"
    else:
        return "Login failed"


@app.route("/write", methods=["GET","POST"])
def write():
    if request.method == "GET":
        return """
        <h2>Write Post</h2>
        <form method='post'>
        title: <input name='title'><br>
        content: <textarea name='content'></textarea><br>
        <input type='submit'>
        </form>
        """

    title = request.form["title"]
    content = request.form["content"]

    conn = sqlite3.connect("site.db")
    cur = conn.cursor()
    cur.execute(f"INSERT INTO posts(title,content) VALUES('{title}','{content}')")
    conn.commit()

    return redirect("/")


@app.route("/readfile")
def readfile():
    filename = request.args.get("name")
    if not filename:
        return "file name required"

    with open(filename) as f:
        return "<pre>" + f.read() + "</pre>"


init_db()
app.run(port=5000, debug=True)
