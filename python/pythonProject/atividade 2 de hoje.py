# Funções para operações matemáticas
def calcular_soma(a, b):
    return a + b


def calcular_subtracao(a, b):
    return a - b


def calcular_multiplicacao(a, b):
    return a * b


def calcular_divisao(a, b):
    return a / b


def mostrar_operacoes():

    num1 = 2
    num2 = 2

    print(f"{num1} + {num2} = {calcular_soma(num1, num2)}")
    print(f"{num1} * {num2} = {calcular_multiplicacao(num1, num2)}")
    print(f"{num1} / {num2} = {calcular_divisao(num1, num2)}")
    print(f"{num1} - {num2} = {calcular_subtracao(num1, num2)}")
    print()


# Executar
if __name__ == "__main__":
    mostrar_operacoes()