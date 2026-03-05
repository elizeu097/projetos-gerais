def calcular_lanche():
    print("\n--- Lancheria: Tabela de Preços ---")
    print("100: Cachorro quente (R$ 1,20) | 101: Bauru simples (R$ 1,30)")
    print("102: Bauru com ovo    (R$ 1,50) | 103: Hambúrguer    (R$ 1,20)")
    print("104: Cheeseburguer   (R$ 1,30) | 105: Refrigerante  (R$ 1,00)")
    
    try:
        codigo = int(input("\nDigite o código do item pedido: "))
        quantidade = int(input("Digite a quantidade: "))
        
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
        print(f"Valor a ser pago: R$ {total:.2f}")
    except ValueError:
        print("Erro: Digite apenas números inteiros para código e quantidade.")