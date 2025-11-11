from flask import Flask, request, jsonify, send_from_directory
from grafo import Grafo
import os

app = Flask(__name__)

mapa = Grafo()

# Configuración del grafo
mapa.agregar_arista("A", "B", 10)
mapa.agregar_arista("A", "D", 20)
mapa.agregar_arista("A", "E", 5)
mapa.agregar_arista("E", "C", 15)
mapa.agregar_arista("B", "C", 5)
mapa.agregar_arista("C", "D", 7)
mapa.agregar_arista("D", "E", 10)

@app.route("/")
def index():
    return send_from_directory('static', 'index.html')

@app.route("/calcular", methods=["POST"])
def calcular():
    data = request.get_json()
    origen = data.get("origen")
    destino = data.get("destino")
    evitar = data.get("evitar", [])  # Aristas a evitar para rutas alternativas

    if not origen or not destino:
        return jsonify({"error": "Origen y destino requeridos"}), 400

    if evitar:
        camino, costo = mapa.encontrar_ruta_alternativa(origen, destino, evitar)
    else:
        camino, costo = mapa.dijkstra(origen, destino)
    
    if costo == float('inf'):
        return jsonify({"error": "No hay camino disponible"}), 404

    return jsonify({"camino": camino, "costo": costo})

@app.route("/calcular-rutas", methods=["POST"])
def calcular_rutas():
    """Calcula dos rutas diferentes para el mismo origen"""
    data = request.get_json()
    origen = data.get("origen")
    destino1 = data.get("destino1")
    destino2 = data.get("destino2")

    if not origen or not destino1 or not destino2:
        return jsonify({"error": "Origen y destinos requeridos"}), 400

    # Primera ruta (más corta)
    camino1, costo1 = mapa.dijkstra(origen, destino1)
    
    # Segunda ruta - evitar aristas de la primera ruta para hacerla diferente
    aristas_a_evitar = []
    for i in range(len(camino1) - 1):
        aristas_a_evitar.append(f"{camino1[i]}-{camino1[i+1]}")
    
    camino2, costo2 = mapa.encontrar_ruta_alternativa(origen, destino2, aristas_a_evitar)
    
    # Si no se encontró ruta alternativa, usar la normal
    if costo2 == float('inf'):
        camino2, costo2 = mapa.dijkstra(origen, destino2)

    return jsonify({
        "ruta1": {"camino": camino1, "costo": costo1},
        "ruta2": {"camino": camino2, "costo": costo2}
    })

if __name__ == "__main__":
    app.run(debug=True)