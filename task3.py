from flask import request, Flask


task3 = Flask(__name__)
# Обробка GET-запиту на сторінку курсу валют
@task3.route("/currency", methods=["GET"])
def get_currency():

    
    today = request.args.get("today")
    key = request.args.get("key")
    print(today,key)
    return "USD - 41,5"

if __name__ == "__main__":
    task3.run(port=8000)

