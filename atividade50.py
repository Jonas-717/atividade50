# Leia o nome do aluno e três notas (0–10). Calcule a média aritmética e mostre:
# “Aprovado” (média ≥ 7.0), “Recuperação” (5.0–6.9) ou “Reprovado” (< 5.0).
# Exiba: Nome: <nome> | Média: X.Y | Situação: <...>.

nome = str(input("Digite o nome do aluno : "))
notas = 0
n = []
while notas < 3:
    notas += 1
    nota = int(input(f"Digite sua nota {notas} : "))
    n.append(nota)

soma = sum(n)
media = soma / notas

print(f"ALUNO : {nome}")
print(f"NOTA : ", round((media), 2))
if media >= 7:
    print("SITUAÇÃO : Aprovado! ")
elif media <= 5:
    print("SITUAÇÃO : Reprovado! ")
else:
    print("SITUAÇÃO : Recuperação! ")