def classificar_nadador():
    print("\n--- Classificação de Nadador ---")
    try:
        idade = int(input("Digite a idade do nadador: "))
        
        if 5 <= idade <= 7:
            categoria = "Infantil A"
        elif 8 <= idade <= 10:
            categoria = "Infantil B"
        elif 11 <= idade <= 13:
            categoria = "Juvenil A"
        elif 14 <= idade <= 17:
            categoria = "Juvenil B"
        elif idade >= 18:
            categoria = "Adulto"
        else:
            categoria = "Idade abaixo do permitido (menor que 5 anos)"
            
        print(f"Categoria: {categoria}")
    except ValueError:
        print("Erro: Digite um número inteiro para a idade.")