from flask import Flask, request, Response

task4 = Flask(__name__)
@task4.route("/currency", methods=["GET"])
def get_content():
    content_type = request.headers.get("Content-Type")
    if content_type == "application/json":
        return {"USD": 41.5}
    elif content_type == "application/xml":
        return Response("<USD>41.5</USD>", mimetype="application/xml")
    else:
        return "Unsupported content type"

if __name__ == "__main__":
    task4.run(port=8000)