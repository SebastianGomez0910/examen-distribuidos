import json
from flask import Flask, jsonify
from flask_cors import CORS
import threading
from kafka import KafkaConsumer, KafkaProducer

app=Flask(__name__)
CORS(app)

KAFKA_BROKER="localhost:9092"
ENTRADA_LISTO="entrada-listo"
PROCESADOR_LISTO="procesador-listo"

PUERTO=5001
GRUPO_PROCESADOR="grupo-procesador"

procesador={}
lock=threading.Lock()