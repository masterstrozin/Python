# Função para textos interativos
def mostrar_textos_interativos():

    print("Este é o primeiro texto.")
    print("Este é o segundo texto.")

    input("\nPressione ENTER para limpar a tela...")

    # Limpa a tela (simulação)
    print("\n" * 50)
    print("Texto diferente após limpar a tela!")
    print()


# Executar
if __name__ == "__main__":
    mostrar_textos_interativos()