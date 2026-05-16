"""
Cálculo de fatorial utilizando biblioteca math.
"""

import math


def calcular_fatorial():
    """
    Calcula o fatorial de um número inteiro informado pelo usuário.
    """
    numero = int(input("Digite um número inteiro: "))  # casting de string para int

    resultado = math.factorial(numero)

    print(f"O fatorial de {numero} é {resultado}")


calcular_fatorial()