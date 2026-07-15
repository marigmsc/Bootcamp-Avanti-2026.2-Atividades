"""
Questão 4
Dada uma lista de números inteiros, escreva uma função para encontrar o
segundo maior valor na lista.
"""

from typing import List, Optional


def segundo_maior(numeros: List[int]) -> Optional[int]:
    """Retorna o segundo maior valor distinto da lista.

    Convertemos a lista para um conjunto (set) para eliminar valores
    repetidos. Em seguida ordenamos de forma decrescente e pegamos o elemento 
    de índice 1. Caso não existam ao menos dois valores distintos, a função
    retorna None.
    """
    distintos = sorted(set(numeros), reverse=True)
    if len(distintos) < 2:
        return None
    return distintos[1]


if __name__ == "__main__":
    exemplo = [3, 7, 1, 9, 9, 5, 8]
    print(f"Entrada: {exemplo}")
    print(f"Segundo maior: {segundo_maior(exemplo)}")
    # Saída esperada: 8

    print(f"Lista com um único valor distinto [4, 4]: {segundo_maior([4, 4])}")
    # Saída esperada: None
