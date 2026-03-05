def executar_exercicios_imagens():
    print("Escolha o algoritmo para rodar:")
    print("1. Crédito Especial Bancário")
    print("2. Cardápio da Lancheria")
    
    opcao = input("\nOpção: ")

    if opcao == '1':
        # --- EXERCÍCIO 18: CRÉDITO ESPECIAL ---
        print("\n--- Cálculo de Crédito Especial ---")
        saldo_medio = float(input("Digite o saldo médio do último ano: R$ "))

        # Simulação do 'caso-de' com filtros (guards)
        match saldo_medio:
            case s if 0 <= s <= 200:
                percentual = 0
                msg = "nenhum crédito"
            case s if 201 <= s <= 400:
                percentual = 0.20
                msg = "20% do valor do saldo médio"
            case s if 401 <= s <= 600:
                percentual = 0.30
                msg = "30% do valor do saldo médio"
            case s if s > 600:
                percentual = 0.40
                msg = "40% do valor do saldo médio"
            case _:
                print("Saldo inválido.")
                return

        valor_credito = saldo_medio * percentual
        print(f"\nSaldo Médio: R$ {saldo_medio:.2f}")
        print(f"Crédito concedido: R$ {valor_credito:.2f} ({msg})")

    elif opcao == '2':
        # --- EXERCÍCIO 16: CARDÁPIO DA LANCHERIA ---
        print("\n--- Cardápio da Lancheria ---")
        print("Cód | Especificação    | Preço")
        print("100 | Cachorro quente  | R$ 1,20")
        print("101 | Bauru simples    | R$ 1,30")
        print("102 | Bauru com ovo    | R$ 1,50")
        print("103 | Hambúrguer       | R$ 1,20")
        print("104 | Cheeseburguer    | R$ 1,30")
        print("105 | Refrigerante     | R$ 1,00")

        try:
            codigo = int(input("\nCódigo do item: "))
            quantidade = int(input("Quantidade: "))

            # Comando 'caso-de' para os códigos do cardápio
            match codigo:
                case 100: preco = 1.20
                case 101: preco = 1.30
                case 102: preco = 1.50
                case 103: preco = 1.20
                case 104: preco = 1.30
                case 105: preco = 1.00
                case _:
                    print("Código inválido!")
                    return

            total = preco * quantidade
            print(f"Valor total a pagar: R$ {total:.2f}")
        except ValueError:
            print("Erro: Digite valores numéricos válidos.")

    else:
        print("Opção inválida.")

# Executa o programa
executar_exercicios_imagens()