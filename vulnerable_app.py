import sqlite3
from flask import Flask, request
app = Flask(__name__)
@app.route("/user")
def user_lookup():
    username = request.args.get("username", "")
    conn = sqlite3.connect("users.db")
    query = "SELECT * FROM users WHERE username = '" + username + "'"
    return str(conn.execute(query).fetchall())
@app.route("/run")
def run_payload():
    return str(eval(request.args.get("expr", "")))
