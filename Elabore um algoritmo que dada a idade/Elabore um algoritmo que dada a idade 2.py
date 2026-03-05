def calcular_media_aluno():
    print("\n--- Média Ponderada do Aluno ---")
    try:
        codigo = input("Digite o código do aluno: ")
        n1 = float(input("Digite a primeira nota: "))
        n2 = float(input("Digite a segunda nota: "))
        n3 = float(input("Digite a terceira nota: "))
        
        # Colocamos as notas em uma lista e ordenamos para identificar a maior
        notas = [n1, n2, n3]
        notas.sort(reverse=True) # A nota no índice 0 será a maior
        
        maior_nota = notas[0]
        outra_1 = notas[1]
        outra_2 = notas[2]
        
        # Cálculo da média ponderada: (Maior * 4 + Outra * 3 + Outra * 3) / (4 + 3 + 3)
        media = (maior_nota * 4 + outra_1 * 3 + outra_2 * 3) / 10
        
        status = "APROVADO" if media >= 5 else "REPROVADO"
        
        print("\n" + "="*30)
        print(f"Código do Aluno: {codigo}")
        print(f"Notas: {n1}, {n2}, {n3}")
        print(f"Média Calculada: {media:.2f}")
        print(f"Status: {status}")
        print("="*30)
        
    except ValueError:
        print("Erro: Digite valores numéricos válidos para as notas.")