from flask import Flask

task1 = Flask(__name__)
# Обробка GET-запиту на головну сторінку
@task1.route("/", methods=["GET"])
def hello_world():
    return "Hello World!"
if __name__ == "__main__":
    task1.run(port=8000)