"""
Questão 2
Escreva uma função que receba uma lista de números e retorne outra lista
com os números primos presentes.
"""

from typing import List


def eh_primo(n: int) -> bool:
    """
    Verifica se um número inteiro é primo.
    Um número primo é maior que 1 e divisível apenas por 1 e por ele mesmo.
    A verificação vai apenas até a raiz quadrada de n, pois se n possui um
    divisor maior que sqrt(n), necessariamente possui outro menor.
    """
    if n < 2:
        return False
    if n == 2:
        return True
    if n % 2 == 0:
        return False
    i = 3
    while i * i <= n:
        if n % i == 0:
            return False
        i += 2
    return True


def numeros_primos(numeros: List[int]) -> List[int]:
    """Retorna uma nova lista apenas com os números primos presentes."""
    return [n for n in numeros if eh_primo(n)]


if __name__ == "__main__":
    exemplo = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 13, 15, 17]
    print(f"Entrada: {exemplo}")
    print(f"Primos:  {numeros_primos(exemplo)}")
    # Saída esperada: [2, 3, 5, 7, 11, 13, 17]
