from flask import Flask, request, jsonify
from flask_cors import CORS
from kafka import KafkaProducer, KafkaConsumer
import json

app=Flask(__name__)
CORS(app)

KAFKA_BROKER="localhost:9092"
Entrada_Listo="entrada-listo"
PROCESADOR_LISTO="procesador-listo"

def crear_entrada():
    while True:
        try:
            producer= KafkaProducer(bootstrap_servers=KAFKA_BROKER, value_serializer=lambda v: json.dumps(v).encode("uft-8"))
            return producer
        except Exception as e:
            time.sleep(3)
producer=crear_entrada

def escuchar_procesador():
    while True:
        try: 
            consumer=KafkaConsumer(
                ENTRADA_LISTO, 
                bootstrap_servers=KAFKA_BROKER,
                group_id="grupo-entrada", 
                auto_offset_reset="earliest", 
                value_deserializer=lambda m: json.load(m.decode("utf-8"))
            )
        except Exception as e:
            time.sleep(3)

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

