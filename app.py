from flask import Flask, render_template, request, jsonify
from ultralytics import YOLO
import cv2
import numpy as np
import base64
import socket

app = Flask(__name__)

# Cargar nuestro modelo entrenado (best.pt debe estar en esta carpeta)
modelo = YOLO("best.pt")

# Nombres en espanol de las clases del dataset
nombres = {
    "black_pod_rot": "Pudrición negra",
    "healthy": "Sana",
    "pod_borer": "Barrenador de la mazorca",
}


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/analizar", methods=["POST"])
def analizar():
    datos = request.get_json()

    # La imagen llega como "data:image/jpeg;base64,xxxx"
    imagen_b64 = datos["imagen"].split(",")[1]
    imagen_bytes = base64.b64decode(imagen_b64)
    arreglo = np.frombuffer(imagen_bytes, np.uint8)
    frame = cv2.imdecode(arreglo, cv2.IMREAD_COLOR)

    # Clasificacion con YOLO
    resultados = modelo(frame, verbose=False)
    probabilidades = resultados[0].probs

    clase = resultados[0].names[probabilidades.top1]
    confianza = float(probabilidades.top1conf)

    # Porcentaje de cada clase (con el nombre original de la clase)
    porcentajes = {}
    for indice, nombre in resultados[0].names.items():
        porcentajes[nombre] = round(float(probabilidades.data[indice]) * 100, 1)

    return jsonify({
        "clase": clase,
        "nombre": nombres.get(clase, clase),
        "confianza": round(confianza * 100, 1),
        "porcentajes": porcentajes
    })


# Saber la IP de la computadora en la red WiFi (para abrir la web en el celular)
def obtener_ip():
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        s.connect(("8.8.8.8", 80))
        ip = s.getsockname()[0]
        s.close()
        return ip
    except Exception:
        return "127.0.0.1"


if __name__ == "__main__":
    print("")
    print("En esta computadora abre:  http://localhost:5000")
    print("En el celular (misma red) abre:  http://" + obtener_ip() + ":5000")
    print("")
    # host="0.0.0.0" permite que el celular se conecte por la red WiFi
    app.run(host="0.0.0.0", port=5000, debug=True)
