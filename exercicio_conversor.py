# função do conversor de temperatura
def  celsius_para_fahrenheit(c):
    fahrenheit = (c * 9/5) + 32
    return fahrenheit

# função de km para milhas
def km_para_milhas(km):
    milhas = km * 0.6
    return milhas

# funçaõ de kilo para libras
def kilo_para_libras(kilo):
    libras = kilo * 2.2
    return libras   

while True:
    
    print("\n===== CONVERSOR DE UNIDADES =====")

    print("1 - Celsius para Fahrenheit")
    print("2 - Quilômetros para Milhas")
    print("3 - Quilogramas para Libras")
    print("4 - Sair")

    opcao = input("Escolha uma opção: ")

    if opcao == "1":
        c = float(input("Digite a temperatura em Celsius: "))
        resultado = celsius_para_fahrenheit(c)
        print(f"Resultado: {resultado:.2f} Fahrenheit")

    elif opcao == "2":
        km = float(input("Digite a distância em Quilômetros: "))
        resultado = km_para_milhas(km)
        print(f"Resultado: {resultado:.2f} Milhas")

    elif opcao == "3":
        kilo = float(input("Digite o peso em Quilogramas: "))
        resultado = kilo_para_libras(kilo)
        print(f"Resultado: {resultado:.2f} Libras")

    elif opcao == "4":
        print("Saindo do programa...")
        break

    else:
        print("Opção inválida. Tente novamente.")