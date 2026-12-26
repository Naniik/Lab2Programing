from flask import request, Flask
import sqlite3

task5 = Flask(__name__)
@task5.route("/data", methods=["POST"])
def get_data():
    content = request.get_data(as_text=True)
    with open("data.txt", "a", encoding="utf-8") as f:
        f.write(content + "\n")
    conn = sqlite3.connect("data.db")
    conn.execute("CREATE TABLE IF NOT EXISTS messages (id INTEGER PRIMARY KEY AUTOINCREMENT, text TEXT)")
    conn.execute("INSERT INTO messages (text) VALUES (?)", (content,))
    conn.commit()
    conn.close()
    return content

if  __name__ == "__main__":
    task5.run(port=8000)