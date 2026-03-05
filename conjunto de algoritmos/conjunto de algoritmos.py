def calcular_telefonia():
    print("\n--- Plano de Telefonia ---")
    minutos = int(input("Digite a quantidade de minutos consumidos: "))
    
    conta = 50.00
    if minutos > 100:
        # Cada minuto excedente custa R$ 2.00
        conta += (minutos - 100) * 2.00
        
    print(f"Valor a pagar: R$ {conta:.2f}")

def calcular_troco():
    print("\n--- Caixa da Mercearia ---")
    try:
        preco_unitario = float(input("Preço unitário do produto: R$ "))
        quantidade = int(input("Quantidade comprada: "))
        dinheiro_recebido = float(input("Dinheiro recebido: R$ "))
        
        total_compra = preco_unitario * quantidade
        
        if dinheiro_recebido >= total_compra:
            troco = dinheiro_recebido - total_compra
            print(f"TROCO = R$ {troco:.2f}")
        else:
            falta = total_compra - dinheiro_recebido
            print(f"DINHEIRO INSUFICIENTE. FALTAM R$ {falta:.2f}")
    except ValueError:
        print("Erro: Insira valores numéricos válidos.")

def menor_de_tres():
    print("\n--- Menor de Três Números ---")
    n1 = int(input("Primeiro valor: "))
    n2 = int(input("Segundo valor: "))
    n3 = int(input("Terceiro valor: "))
    
    # Lógica para encontrar o menor
    if n1 <= n2 and n1 <= n3:
        menor = n1
    elif n2 <= n3:
        menor = n2
    else:
        menor = n3
        
    print(f"MENOR = {menor}")

# --- Menu para os novos exercícios ---
while True:
    print("\n" + "="*25)
    print("      NOVOS EXERCÍCIOS")
    print("==========================")
    print("1. Telefonia (Minutos)")
    print("2. Troco Mercearia (Ex 02 e 04)")
    print("3. Menor de Três Números")
    print("0. Sair")
    
    opcao = input("\nEscolha uma opção: ")

    if opcao == '1':
        calcular_telefonia()
    elif opcao == '2':
        calcular_troco()
    elif opcao == '3':
        menor_de_tres()
    elif opcao == '0':
        print("Encerrando...")
        break
    else:
        print("Opção inválida!")