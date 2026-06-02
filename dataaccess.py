# dataaccess.py
import sqlite3
from models import User, Item, Order
DB_PATH = "instance/database.db"
def get_connection(autocommit=False):
 con = sqlite3.connect(DB_PATH)
 con.row_factory = sqlite3.Row
 con.execute("PRAGMA foreign_keys = ON")
 if autocommit:
  con.isolation_level = None
 return con
def auth(username, password):
 query = "SELECT * FROM users WHERE username = ? AND password =?"
 con = get_connection()
 try:
  cur = con.cursor()
  cur.execute(query, (username, password))
  row = cur.fetchone()
  if not row:
   return None
  user = User()
  user.id = row["id"]
  user.username = row["username"]
  user.password = row["password"]
  return user
 finally:
  con.close()
def add_user(user):
 query = "INSERT INTO users (username, password) VALUES (?, ?)"
 con = get_connection(autocommit=False)
 try:
  cur = con.cursor()
  cur.execute(query, (user.username, user.password))
  user.id = cur.lastrowid
  con.commit()
  return user
 except Exception:
  con.rollback()
  raise
 finally:
  con.close()