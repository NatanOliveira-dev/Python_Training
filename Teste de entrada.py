def notas_alunos():
    medias = []
    aprovados = 0

    for i in range(5):
        print(f"\n{i + 1}° Aluno:\n")

        notas = []
                
        for j in range(4):
            while True: 
                try:
                    nota = float(input(f"Informe a {j + 1}ª nota: "))

                    if 0 <= nota <= 10:
                        notas.append(nota)
                        break
                    else:
                        print("Nota inválida. Digite somente números e notas entre 0 e 10!")

                except ValueError:
                    print("Nota inválida. Digite somente números e notas entre 0 e 10!")       

        media = sum(notas) / len(notas)
        medias.append(media)

        if media >= 7:
            aprovados += 1

    return aprovados, medias


aprovados, medias = notas_alunos()

for n in range(len(medias)):
    print(f"Aluno {n + 1}°\n Média:{medias[n]:.1f}")

print(f"\nAprovados no período: {aprovados}")