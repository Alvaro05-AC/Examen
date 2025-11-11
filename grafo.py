import heapq
from collections import defaultdict

class Grafo:
    def __init__(self):
        self.grafo = {}

    def agregar_arista(self, u, v, peso):
        self.grafo.setdefault(u, {})[v] = peso
        self.grafo.setdefault(v, {})[u] = peso

    def dijkstra(self, inicio, fin):
        if inicio not in self.grafo or fin not in self.grafo:
            return [], float('inf')
            
        dist = {nodo: float('inf') for nodo in self.grafo}
        dist[inicio] = 0
        previo = {}
        pq = [(0, inicio)]

        while pq:
            costo, actual = heapq.heappop(pq)
            
            if actual == fin:
                break
                
            if costo > dist[actual]:
                continue
                
            for vecino, peso in self.grafo[actual].items():
                nuevo = costo + peso
                if nuevo < dist[vecino]:
                    dist[vecino] = nuevo
                    previo[vecino] = actual
                    heapq.heappush(pq, (nuevo, vecino))

        if dist[fin] == float('inf'):
            return [], float('inf')
            
        camino = []
        nodo = fin
        while nodo != inicio:
            camino.insert(0, nodo)
            nodo = previo[nodo]
        camino.insert(0, inicio)
        
        return camino, dist[fin]

    def encontrar_ruta_alternativa(self, inicio, fin, evitar_aristas=[]):
        """Encuentra una ruta alternativa que no use las aristas especificadas"""
        if inicio not in self.grafo or fin not in self.grafo:
            return [], float('inf')
            
        # Crear grafo temporal sin las aristas a evitar
        grafo_temp = {}
        for nodo, vecinos in self.grafo.items():
            grafo_temp[nodo] = {}
            for vecino, peso in vecinos.items():
                arista_id1 = f"{nodo}-{vecino}"
                arista_id2 = f"{vecino}-{nodo}"
                if arista_id1 not in evitar_aristas and arista_id2 not in evitar_aristas:
                    grafo_temp[nodo][vecino] = peso

        # Aplicar Dijkstra en el grafo temporal
        dist = {nodo: float('inf') for nodo in grafo_temp}
        dist[inicio] = 0
        previo = {}
        pq = [(0, inicio)]

        while pq:
            costo, actual = heapq.heappop(pq)
            
            if actual == fin:
                break
                
            if costo > dist[actual]:
                continue
                
            if actual in grafo_temp:
                for vecino, peso in grafo_temp[actual].items():
                    nuevo = costo + peso
                    if nuevo < dist[vecino]:
                        dist[vecino] = nuevo
                        previo[vecino] = actual
                        heapq.heappush(pq, (nuevo, vecino))

        if dist[fin] == float('inf'):
            return [], float('inf')
            
        camino = []
        nodo = fin
        while nodo != inicio:
            camino.insert(0, nodo)
            nodo = previo[nodo]
        camino.insert(0, inicio)
        
        return camino, dist[fin]