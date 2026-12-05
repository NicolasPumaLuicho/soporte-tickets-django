from collections import deque

from .grafo import Grafo


def red_de_areas(areas):
    nombres = [area.nombre for area in areas]
    red = Grafo(nombres, es_dirigido=True)
    for area in areas:
        for destino in area.deriva_a.all():
            red.agregar_arista(area.nombre, destino.nombre)
    return red


def ruta_mas_corta(red, desde, hasta):
    if desde == hasta:
        return [desde]
    padres = {desde: None}
    cola = deque([desde])
    while cola:
        actual = cola.popleft()
        for vecino in red.vecinos(actual):
            if vecino in padres:
                continue
            padres[vecino] = actual
            if vecino == hasta:
                ruta = []
                paso = hasta
                while paso is not None:
                    ruta.append(paso)
                    paso = padres[paso]
                ruta.reverse()
                return ruta
            cola.append(vecino)
    return []
