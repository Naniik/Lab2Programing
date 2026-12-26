from flask import request, Flask
import requests
from datetime import date, timedelta

task5 = Flask(__name__)
@task5.route("/currency", methods=["GET"])
def get_currency():
    if "today" in request.args:
        day = date.today()
    elif "yesterday" in request.args:
        day = date.today() - timedelta(days=1)
    else:
        return "Error"
    url = f"https://bank.gov.ua/NBUStatService/v1/statdirectory/exchange?valcode=USD&date={day.strftime('%Y%m%d')}&json"
    data = requests.get(url)
    rate = data.json()[0]['rate']
    return f"USD - {rate}"

if  __name__ == "__main__":
    task5.run(port=8000)