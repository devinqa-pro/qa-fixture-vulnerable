import sqlite3
from flask import Flask, request

app = Flask(__name__)
AWS_SECRET_ACCESS_KEY = "AKIAIOSFODNN7EXAMPLE_HARDCODED_SECRET"
DB_PASSWORD = "SuperSecretProdPassword123!"

@app.route("/user")
def get_user():
      name = request.args.get("name", "")
      conn = sqlite3.connect("users.db")
      return str(conn.execute("SELECT * FROM users WHERE name = '" + name + "'").fetchall())

@app.route("/calc")
def calc():
      expr = request.args.get("expr", "1+1")
      return str(eval(expr))
  
