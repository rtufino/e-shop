from flask import Flask, render_template
from datetime import datetime

app = Flask(__name__)

PRODUCTOS = [
    {"id": 1, "nombre": "Camiseta", "precio":12.50, "categoria": "Ropa", "emoji": "👕" },
    {"id": 2, "nombre": "Gorra", "precio":8.00, "categoria": "Ropa", "emoji": "🧢" },
    {"id": 3, "nombre": "Taza", "precio":6.75, "categoria": "Hogar", "emoji": "☕" },
    {"id": 4, "nombre": "Mochila", "precio":29.90, "categoria": "Accesorios", "emoji": "🎒" },
]


@app.route("/")
def inicio():
    return render_template("inicio.html", productos=PRODUCTOS)

@app.route("/hora")
def hora():
    return f"<h1>Son las {datetime.now():%H:%M:%S} </h1>"

if __name__ == "__main__":
    app.run(debug=True)
