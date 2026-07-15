"""
Questão 5
Crie uma função que receba uma lista de tuplas, cada uma contendo o nome e
a idade de uma pessoa, e retorne a lista ordenada pelo nome das pessoas em
ordem alfabética.
"""

from typing import List, Tuple


def ordenar_por_nome(pessoas: List[Tuple[str, int]]) -> List[Tuple[str, int]]:
    """Ordena uma lista de tuplas (nome, idade) pelo nome em ordem alfabética.

    Usa sorted() com uma função de chave (key) que aponta para o primeiro
    elemento de cada tupla (o nome). O str.lower na chave torna a ordenação
    insensível a maiúsculas/minúsculas.
    """
    return sorted(pessoas, key=lambda pessoa: pessoa[0].lower())


if __name__ == "__main__":
    pessoas = [("Carlos", 30), ("ana", 25), ("Bruno", 40), ("Daniela", 22)]
    print(f"Entrada: {pessoas}")
    print(f"Ordenada: {ordenar_por_nome(pessoas)}")
    # Saída esperada: [('ana', 25), ('Bruno', 40), ('Carlos', 30), ('Daniela', 22)]
