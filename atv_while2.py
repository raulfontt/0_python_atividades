import random

numero_usuario = 0
maximo = int(input("Digite até qual número voce quer jogar? "))
numero_secreto = random.randint(1, maximo)

qtde_chance = int(input("Quantas chances voce quer ter para tentar acertar? "))

while (numero_secreto != numero_usuario) and qtde_chance > 0:
    numero_usuario = int(input("Digite um novo número: "))
    if numero_secreto > numero_usuario: 
        print("O número secreto é maior.")
    elif numero_secreto < numero_usuario:
        print("O número secreto é menor.")
    else:
        print("Acertou o número.")
    qtde_chance -= 1
    print(f"{qtde_chance} chances sobrando.")

if qtde_chance == 0 and (numero_secreto != numero_usuario):
    print(f"Suas chances acabaram. O número secreto é: {numero_secreto}")



'''Vamos Melhorar aquele jogo! 
No mesmo programa, vamos deixar o usuário escolher de 1 até qual número podemos adivinhar.
Também vamos gerar um número aleatório para o jogador tentar acertar. 

Além disso, o usuário dirá a quantidade de chances para acertar o número.

Se acabarem as chances dele, avise isso e mostra o secreto.

Utilize também import random, random.randint() e or ou and'''