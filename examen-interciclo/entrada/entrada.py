from flask import Flask, request, jsonify
from flask_cors import CORS

CORS(app)

entrada_db = {}
@app.route("/entrada", methods=["POST"])
def crear_entrada():
    datos=request.get_json(slent=True) or {}
    cantidad = datos.get("cantidad")
    precio_uni = datos.get("precio_uni", 0.0)

    nueva_entrada= {
        "cantidad": cantidad,
        "precio_uni": precio_uni
    }

    entrada_db[cantidad]=nueva_entrada

    