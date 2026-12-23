qtde_capricho = 10
qtde_ingredientes = 10
status = "neutro"
while status == "neutro":
    pontosCapricho = int(input("Quantos pontos de capricho para esse prato? "))
    pontosIngrediente = int(input("Quantos pontos de ingredientes para esse prato? "))

    if pontosCapricho > qtde_capricho:
        pontosCapricho = qtde_capricho
        qtde_capricho = 0
        print(f"Você tentou usar mais capricho do que tem disponível. Só conseguiu usar {pontosCapricho} e não sobrou nenhum ponto.")
    if pontosIngrediente > qtde_ingredientes:
        pontosIngrediente = qtde_ingredientes
        qtde_ingredientes = 0
        print(f"Você tentou usar mais ingrediendes do que tem disponível. Só conseguiu usar {pontosCapricho} e não sobrou nenhum ingrediente.")




'''1. Vamos cozinhar! Você é um chef de cozinha tentando impressionar um crítico gastronômico para conseguir a sua estrela Michelin.  
Começamos com 10 pontos de capricho e 10 pontos de ingredientes.
Você irá continuar trazendo pratos até o crítico ficar impressionado ou horrorizado.
Para cada prato, o usuário deve escolher uma quantidade de pontos para gastar de capricho e ingredientes.

2. Se o usuário escolher uma quantidade maior de pontos do que tem, ele irá usar tudo que tem ao invés do número escolhido. 
Se o usuário tentar usar uma quantidade negativa, usa 0. 
Em casos normais, subtraia a quantidade de pontos que ele escolheu usar do total de pontos que ele tem disponível.
O nível do prato é 1.5*capricho + ingredientes-3 

Continua=>'''