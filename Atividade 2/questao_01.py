"""
Questão 1
Escreva uma função que receba uma lista de números e retorne outra lista
com os números ímpares.
"""

from typing import List


def numeros_impares(numeros: List[int]) -> List[int]:
    """
    Retorna uma nova lista contendo apenas os números ímpares.
    Um número é ímpar quando o resto da divisão por 2 é diferente de zero
    (n % 2 != 0). 
    """
    return [n for n in numeros if n % 2 != 0]


if __name__ == "__main__":
    exemplo = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, -3, -4]
    print(f"Entrada: {exemplo}")
    print(f"Ímpares: {numeros_impares(exemplo)}")
    # Saída esperada: [1, 3, 5, 7, 9, -3]
