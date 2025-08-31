"""
Programa 2: Ordenación de una Fila de una Matriz (Bubble Sort)
--------------------------------------------------------------
Ordena de forma ascendente una fila específica de una matriz 3x3,
mostrando la matriz original y la nueva matriz con la fila ordenada.
"""

from typing import List

Matriz = List[List[int]]

def bubble_sort(lista: List[int]) -> List[int]:
    """Implementación simple de Bubble Sort que devuelve una *nueva* lista ordenada."""
    arr = lista[:]  # copia para no modificar la lista original
    n = len(arr)
    for i in range(n):
        hubo_intercambio = False
        for j in range(0, n - i - 1):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                hubo_intercambio = True
        if not hubo_intercambio:
            break  # optimización: ya está ordenada
    return arr

def ordenar_fila(matriz: Matriz, indice_fila: int) -> Matriz:
    """Devuelve una nueva matriz con la fila indicada ordenada ascendentemente."""
    if indice_fila < 0 or indice_fila >= len(matriz):
        raise IndexError("El índice de fila está fuera de rango.")
    nueva = [fila[:] for fila in matriz]
    nueva[indice_fila] = bubble_sort(nueva[indice_fila])
    return nueva

if __name__ == "__main__":
    matriz = [
        [8, 3, 5],
        [1, 9, 2],
        [7, 4, 6],
    ]
    fila_a_ordenar = 1  # 0=primera fila, 1=segunda, 2=tercera

    print("Matriz original:")
    for fila in matriz:
        print(fila)

    nueva_matriz = ordenar_fila(matriz, fila_a_ordenar)

    print(f"\nOrdenando la fila {fila_a_ordenar} ascendentemente (Bubble Sort)...")
    print("\nMatriz resultante:")
    for fila in nueva_matriz:
        print(fila)