"""Lab 4.2: look inside the SQLite database file that the Tasks API writes.

Run (from the labs folder):  python peek_db.py
"""
import sqlite3

connection = sqlite3.connect("tasks_api/instance/tasks.db")
print("Tables :", [row[0] for row in connection.execute("SELECT name FROM sqlite_master WHERE type='table'")])
print("Columns:", [row[1] for row in connection.execute("PRAGMA table_info(task)")])
for row in connection.execute("SELECT id, title, done, priority, created FROM task"):
    print("Row    :", row)
connection.close()
