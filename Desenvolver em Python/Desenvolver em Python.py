def calcular_custo_carro():
    print("\n--- Custo de Carro Novo ---")
    try:
        custo_fabrica = float(input("Digite o custo de fábrica do veículo: R$ "))
        
        # Percentuais definidos pelo enunciado
        perc_distribuidor = 0.28 # 28%
        impostos = 0.45         # 45%
        
        # O cálculo é aplicado sobre o custo de fábrica
        valor_distribuidor = custo_fabrica * perc_distribuidor
        valor_impostos = custo_fabrica * impostos
        
        custo_consumidor = custo_fabrica + valor_distribuidor + valor_impostos
        
        print(f"O custo final ao consumidor é: R$ {custo_consumidor:.2f}")
    except ValueError:
        print("Erro: Digite um valor numérico válido.")

def calcular_peso_ideal():
    print("\n--- Cálculo de Peso Ideal ---")
    try:
        altura = float(input("Digite a altura (ex: 1.75): "))
        sexo = input("Digite o sexo (M para masculino / F para feminino): ").upper().strip()
        
        if sexo == 'M':
            peso_ideal = (72.7 * altura) - 58
            print(f"O seu peso ideal (masculino) é: {peso_ideal:.2f} kg")
        elif sexo == 'F':
            peso_ideal = (62.1 * altura) - 44.7
            print(f"O seu peso ideal (feminino) é: {peso_ideal:.2f} kg")
        else:
            print("Sexo inválido! Use M ou F.")
    except ValueError:
        print("Erro: Digite uma altura válida.")

def calcular_aproveitamento_aluno():
    print("\n--- Média de Aproveitamento (MA) ---")
    try:
        id_aluno = input("Digite o número de identificação do aluno: ")
        n1 = float(input("Digite a Nota 1: "))
        n2 = float(input("Digite a Nota 2: "))
        n3 = float(input("Digite a Nota 3: "))
        me = float(input("Digite a média dos exercícios (ME): "))
        
        # Fórmula: MA = (Nota1 + Nota2 x 2 + Nota3 x 3 + ME) / 7
        ma = (n1 + (n2 * 2) + (n3 * 3) + me) / 7
        
        print("\n" + "="*30)
        print(f"Aluno ID: {id_aluno}")
        print(f"Notas: {n1}, {n2}, {n3} | ME: {me}")
        print(f"Média de Aproveitamento: {ma:.2f}")
        print("="*30)
    except ValueError:
        print("Erro: Digite notas válidas.")

# Menu Principal
while True:
    print("\n==========================")
    print("      MENU DE CÁLCULOS")
    print("==========================")
    print("1. Custo de Carro Novo")
    print("2. Peso Ideal")
    print("3. Média de Aproveitamento")
    print("0. Sair")
    
    opcao = input("\nEscolha uma opção: ")

    if opcao == '1':
        calcular_custo_carro()
    elif opcao == '2':
        calcular_peso_ideal()
    elif opcao == '3':
        calcular_aproveitamento_aluno()
    elif opcao == '0':
        print("Saindo do programa...")
        break
    else:
        print("Opção inválida!")