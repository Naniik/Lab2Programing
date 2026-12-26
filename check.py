import sqlite3

conn = sqlite3.connect("data.db")
rows = conn.execute("SELECT * FROM messages").fetchall()
print(rows)
conn.close()