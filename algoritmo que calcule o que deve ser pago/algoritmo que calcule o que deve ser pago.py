def calcular_pagamento():
    print("\n--- Cálculo de Pagamento ---")
    try:
        preco_etiqueta = float(input("Digite o preço normal do produto: R$ "))
        print("Códigos de Condição de Pagamento:")
        print("1 - À vista (Dinheiro/Cheque): 10% de desconto")
        print("2 - À vista (Cartão): 15% de desconto")
        print("3 - Em 2x: Preço normal (sem juros)")
        print("4 - Em 2x: Preço normal + 10% de juros")
        
        codigo = int(input("Escolha o código da condição: "))

        if codigo == 1:
            valor = preco_etiqueta * 0.90
        elif codigo == 2:
            valor = preco_etiqueta * 0.85
        elif codigo == 3:
            valor = preco_etiqueta
            print(f"Parcelado em 2x de: R$ {valor/2:.2f}")
        elif codigo == 4:
            valor = preco_etiqueta * 1.10
            print(f"Parcelado em 2x de: R$ {valor/2:.2f}")
        else:
            print("Código de pagamento inválido!")
            return

        print(f"O valor final a ser pago é: R$ {valor:.2f}")
    except ValueError:
        print("Erro: Digite valores numéricos válidos.")

def calcular_imc():
    print("\n--- Cálculo de IMC ---")
    try:
        peso = float(input("Digite o peso (kg): "))
        altura = float(input("Digite a altura (ex: 1.75): "))
        
        # Fórmula do IMC: peso / altura²
        imc = peso / (altura ** 2)
        
        print(f"Seu IMC é: {imc:.1f}")
        
        if imc < 18.5:
            condicao = "Abaixo do peso"
        elif 18.5 <= imc < 25:
            condicao = "Peso normal"
        elif 25 <= imc < 30:
            condicao = "Acima do peso"
        else:
            condicao = "Obeso"
            
        print(f"Condição: {condicao}")
    except ValueError:
        print("Erro: Digite valores válidos para peso e altura.")
    except ZeroDivisionError:
        print("Erro: A altura não pode ser zero.")

# Menu Principal Expandido
while True:
    print("\n" + "="*26)
    print("      MENU PRINCIPAL")
    print("="*26)
    print("1. Tabuada")
    print("2. Combustível (Descontos)")
    print("3. Condição de Pagamento")
    print("4. Cálculo de IMC")
    print("0. Sair")
    
    opcao = input("\nEscolha uma opção: ")

    if opcao == '1':
        # Reutilizando lógica anterior
        n = int(input("Tabuada de qual número? "))
        for i in range(1, 11): print(f"{i} X {n} = {i*n}")
    elif opcao == '2':
        calcular_combustivel() # Função definida no código anterior
    elif opcao == '3':
        calcular_pagamento()
    elif opcao == '4':
        calcular_imc()
    elif opcao == '0':
        print("Saindo... Até logo!")
        break
    else:
        print("Opção inválida!")
        