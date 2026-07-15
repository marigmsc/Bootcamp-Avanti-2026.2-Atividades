"""
Questão 3
Escreva uma função que receba duas listas e retorne outra lista com os
elementos que estão presentes em apenas uma das listas.

"""

from typing import List


def elementos_exclusivos(lista_a: List, lista_b: List) -> List:
    """Retorna os elementos presentes em apenas uma das listas.

    Usa conjuntos (set) e o operador de diferença simétrica (^), que
    devolve exatamente os itens que estão em um conjunto ou no outro,
    porém não na interseção. Elementos duplicados são desconsiderados,
    pois sets não armazenam repetições.
    """
    return list(set(lista_a) ^ set(lista_b))


if __name__ == "__main__":
    a = [1, 2, 3, 4, 5]
    b = [4, 5, 6, 7, 8]
    print(f"Lista A: {a}")
    print(f"Lista B: {b}")
    print(f"Exclusivos: {sorted(elementos_exclusivos(a, b))}")
    # Saída esperada: [1, 2, 3, 6, 7, 8]
