# ordenar_fila_matriz.py
# Programa 2: Ordenar una FILA de una matriz 2D usando Bubble Sort (ascendente)

from typing import List, Tuple, Optional

Matriz = List[List[int]]

def buscar_en_matriz(matriz: Matriz, objetivo: int) -> Tuple[bool, Optional[Tuple[int, int]]]:
    """Búsqueda lineal en una matriz 2D.
    Devuelve (True, (fila, columna)) si se encuentra; de lo contrario (False, None).
    """
    for i, fila in enumerate(matriz):
        for j, valor in enumerate(fila):
            if valor == objetivo:
                return True, (i, j)
    return False, None

if __name__ == "__main__":
    matriz = [
        [8, 3, 5],
        [1, 9, 2],
        [7, 4, 6],
    ]
    objetivo = 9  # cambia este valor para probar otros casos

    encontrado, pos = buscar_en_matriz(matriz, objetivo)
    print("Matriz:")
    for fila in matriz:
        print(fila)
    print(f"Buscando: {objetivo}")

    if encontrado and pos is not None:
        print(f" Valor {objetivo} encontrado en la posición (fila={pos[0]}, columna={pos[1]}).")
    else:
        print(f" Valor {objetivo} no se encontró en la matriz.")
