# Função para mostrar tabuada
def mostrar_tabuada(numero):
   
    for i in range(1, 11):
        resultado = numero * i
        print(f"{numero} x {i:2} = {resultado:2}")
    print()

# Executar
if __name__ == "__main__":
    mostrar_tabuada(5)