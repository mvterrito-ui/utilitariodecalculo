"""
Conversor de temperatura de Celsius para Fahrenheit.
"""

def converter_temperatura():
    """
    Converte temperatura de Celsius para Fahrenheit.
    """
    celsius = float(input("Digite a temperatura em Celsius: "))  # casting de string para float

    fahrenheit = (celsius * 9/5) + 32

    print(f"A temperatura convertida é {fahrenheit:.2f} graus Fahrenheit.")


converter_temperatura()