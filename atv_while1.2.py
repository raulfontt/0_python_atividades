import random

numero_usuario = 0
numero_secreto = random.randint(1, 10)


while numero_secreto != numero_usuario:
    numero_usuario = int(input("Digite um novo número: "))
    if numero_secreto > numero_usuario: 
        print("O número secreto é maior.")
    elif numero_secreto < numero_usuario:
        print("O número secreto é menor.")
    else:
        print("Acertou o número.")

    





"""Vamos criar um jogo que pede ao usuário para adivinhar um número secreto entre 1 e 10.

O usuário deve digitar o número que ele está tentando adivinhar e o programa deve dizer se o número secreto é maior, menor ou se ele acertou.

O jogo deve continuar até o usuário acertar."""