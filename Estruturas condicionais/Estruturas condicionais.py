def calcular_credito_especial():
    print("\n--- Crédito Especial Bancário ---")
    saldo_medio = float(input("Digite o saldo médio do último ano: R$ "))

    # Simulação do 'caso-de' usando match-case (Python 3.10+)
    # Como match-case geralmente funciona com valores exatos, 
    # usamos 'if' dentro do case para faixas de valores.
    
    match saldo_medio:
        case s if 0 <= s <= 200:
            percentual = 0
        case s if 201 <= s <= 400:
            percentual = 0.20
        case s if 401 <= s <= 600:
            percentual = 0.30
        case s if s > 600:
            percentual = 0.40
        case _:
            print("Saldo inválido!")
            return

    valor_credito = saldo_medio * percentual
    print(f"Saldo Médio: R$ {saldo_medio:.2f}")
    print(f"Valor do Crédito: R$ {valor_credito:.2f} ({percentual*100:.0f}%)")