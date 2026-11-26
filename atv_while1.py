import random

numero_usuario = int(input("Digite seu número: "))
numero_secreto = random.randint(1, 10)

if numero_secreto == numero_usuario:
    print("Acertou o número")
else:
    while numero_secreto != numero_usuario:
        if numero_secreto > numero_usuario: 
            print("O número secreto é maior.")
            numero_usuario = int(input("Digite um novo número: "))
        elif numero_secreto < numero_usuario:
            print("O número secreto é menor.")
            numero_usuario = int(input("Digite um novo número: "))
    
print("Acertou o número.")




"""Vamos criar um jogo que pede ao usuário para adivinhar um número secreto entre 1 e 10.

O usuário deve digitar o número que ele está tentando adivinhar e o programa deve dizer se o número secreto é maior, menor ou se ele acertou.

O jogo deve continuar até o usuário acertar."""