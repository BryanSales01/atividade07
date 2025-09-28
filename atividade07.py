# Atividade 9 – Média de Notas
# Leia três notas de um aluno.
# Calcule e mostre a média final.

nota1 = float(input("Digite a Primeira Nota : "))
nota2 = float(input("Digite a Segunda Nota : "))
nota3 = float(input("Digite a Terceira Nota : "))

somar_notas = nota1 + nota2 + nota3
dividir = 3
media = somar_notas / dividir

print("A Sua média é : ", media)