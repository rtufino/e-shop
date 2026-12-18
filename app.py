from flask import Flask, render_template
from datetime import datetime

app = Flask(__name__)

@app.route("/")
def inicio():
    return render_template("inicio.html")

@app.route("/hora")
def hora():
    return f"<h1>Son las {datetime.now():%H:%M:%S} </h1>"

if __name__ == "__main__":
    app.run(debug=True)
