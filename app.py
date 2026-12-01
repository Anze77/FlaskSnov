# pip install flask
from flask import Flask, render_template, request
app = Flask(__name__)

@app.route("/", methods =["GET","POST"])
def index():
    i = 0
    if request.method == "GET":
        return render_template("index.html")

    elif request.method == "POST":
        ure = int(request.form["ure"])
        place = int(request.form["place"])
        i = ure * place
        print(ure, place, i)
        return render_template("index.html", ure = ure, place = place, Izračun = i)


app.run(port = 4242)

