import random
print("Aang só domina o elemento onde ele nasce e precisar dominar os outros 3 elementos e o estado avatar antes da luta contrao senhor Ozai.")

tempo = int(input("Quantos dias você tem até o meteoro Sozin? "))
dominou_ar = False
dominou_agua = False
dominou_terra = False
dominou_fogo = False
dominou_estado_avatar = False

nacao_atual = random.randint(1,4)

if nacao_atual == 1:
    nacao_atual = "agua"
    dominou_agua = True
elif nacao_atual == 2:
    nacao_atual = "terra"
    dominou_terra = True
elif nacao_atual == 3:
    nacao_atual = "fogo"
    dominou_fogo = True
elif nacao_atual == 4:
    nacao_atual = "ar"
    dominou_ar = True

print(f"Você nasceu na nação {nacao_atual} e já domina esse elemento.")

while tempo > 0:
    print(f"Você tem {tempo} dias até o meteoro e está na nação {nacao_atual}.")
    elemento = input("Qual elemento você quer aprender? ")

# Validação da variável elemento: se o usuário tentar dominar um elemento que já domina ou escrever errado ou quis dominar o estado avatar antes de dominar os 4 elementos:
    while (elemento == "ar" and dominou_ar == True) or (elemento == "terra" and dominou_terra == True) or (elemento == "agua" and dominou_agua == True) or (elemento == "fogo" and dominou_fogo == True) or (elemento == "estado avatar" and dominou_estado_avatar == True) or (elemento != "ar" and elemento != "agua" and elemento != "terra" and elemento != "fogo" and elemento != "estado avatar") or ((elemento == "estado avatar") and (dominou_ar == False or dominou_agua == False or dominou_terra == False or dominou_fogo == False)):
        if elemento != "ar" and elemento != "agua" and elemento != "terra" and elemento != "fogo" and elemento != "estado avatar":
            print("Isso não é um elemento. Digite novamente")
        elif (elemento == "estado avatar") and (dominou_ar == False or dominou_agua == False or dominou_terra == False or dominou_fogo == False):
            print("Aanga precisa dominar os 4 elementos para aprender o estado avatar.")
        else:
            print(f"Você já domina {elemento}. Escolha outro elemento.")
        elemento = input("Qual elemento você quer aprender? ")

# Distância para o próximo elemento:





"""🌊🔥🪨💨 Atividade Python: O Treinamento do Avatar


Pergunte ao usuário que elemento ele quer aprender (obs: só pode aprender o estado avatar depois de dominar os 4 elementos)

Pergunte a quantos dias de viagem o avatar está da nação do elemento desejado (Ele começa na nação da agua, está longe da nação da terra e mais longe ainda da nação do fogo, e a nação do ar não existe mais mas ele já sabe dominar o ar)

Passe os dias até a chegada.

Sorteie quantos dias eles demoram até encontrar um dobrador desse elemento disposto a treinar o Aang.

Sorteie a chance do aang ter afinidade com seu treinador. Se tiver afinidade, eles começam o treino, se não, procuram outro treinador.

A dificuldade de aprender o elemento depende da afinidade que Aang tem com esse elemento. Aang tem facilidade com agua (parece com ar), dificuldade com terra e a dificuldade com o fogo depende da afinidade com o seu mestre. 

A dificuldade de aprender vai definir o tempo de aprendizado. O usuário pode escolher trocar de elemento ou trocar de mestre se achar o tempo muito alto.

Se o usuário confirmar o treino, faça o tempo do treino passar.

Ao final do código, testamos se ele dominou os 4 elementos e o estado avatar. Se dominou ele luta o senhor Ozai e ganha! Se dominou os 4 elementos mas não o estado avatar, ele luta com o senhor Ozai e perde. Se ele não dominou os 4 elementos, ele não luta e o mundo é destruido

"""