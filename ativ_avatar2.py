
import random

# 1. APRESENTAÇÃO
''''- Encontrar um treinador leva de 1 a 10 dias.
- A afinidade é sorteada entre 1 e 100.
- Afinidade de 50 ou mais significa que o treinador combina com Aang.
- Se não houver afinidade, Aang procura outro mestre e gasta mais dias.
- Se não houver tempo suficiente, o treinamento não acontece.
- Depois de cada elemento dominado, o jogador escolhe o próximo.'''

print("Aang precisa dominar os 4 elementos e o Estado Avatar antes da luta contra o Senhor Ozai.")

# Pergunta quantos dias faltam para a chegada do meteoro Sozin
tempo = int(input("Quantos dias você tem até o meteoro Sozin? "))

# Inicialmente, Aang não domina nenhum elemento
dominou_ar = False
dominou_agua = False
dominou_terra = False
dominou_fogo = False
dominou_estado_avatar = False

# Sorteia aleatoriamente a nação onde Aang nasceu
# 1 = Água | 2 = Terra | 3 = Fogo | 4 = Ar
nacao_atual = random.randint(1, 4)

# Define a nação de nascimento e o elemento que Aang já domina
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

# Variável que controla se Aang continuará sua jornada
continuar_jornada = True

# 2. LOOP PRINCIPAL DA JORNADA

# A jornada continua enquanto houver dias disponíveis,
# Aang não dominar o Estado Avatar e decidir continuar.
while tempo > 0 and dominou_estado_avatar == False and continuar_jornada == True:

    print(f"Dias restantes até o meteoro: {tempo}")
    print(f"Localização atual: nação {nacao_atual}")

    # Pergunta qual elemento Aang deseja aprender
    elemento = input("Qual elemento você quer aprender? ")

    # ======================================================
    # 3. VALIDAÇÃO DO ELEMENTO ESCOLHIDO
    # ======================================================

    # Verifica se o elemento já foi dominado,
    # se foi digitado incorretamente ou se o jogador
    # tentou aprender o Estado Avatar antes da hora.
    while (elemento == "ar" and dominou_ar == True) or (elemento == "agua" and dominou_agua == True) or (elemento == "terra" and dominou_terra == True) or (elemento == "fogo" and dominou_fogo == True) or (elemento == "estado avatar" and dominou_estado_avatar == True) or (elemento != "ar" and elemento != "agua" and elemento != "terra" and elemento != "fogo" and elemento != "estado avatar") or (elemento == "estado avatar" and (dominou_ar == False or dominou_agua == False or dominou_terra == False or dominou_fogo == False)):

        if elemento != "ar" and elemento != "agua" and elemento != "terra" and elemento != "fogo" and elemento != "estado avatar":
            print("Isso não é um elemento. Digite novamente.")

        elif elemento == "estado avatar" and (dominou_ar == False or dominou_agua == False or dominou_terra == False or dominou_fogo == False):
            print("Aang precisa dominar os 4 elementos para aprender o Estado Avatar.")

        else:
            print(f"Você já domina {elemento}. Escolha outro elemento.")

        elemento = input("Qual elemento você quer aprender? ")


    # 4. TREINAMENTO DO ESTADO AVATAR

    # O Estado Avatar só pode ser aprendido depois que
    # Aang dominar os quatro elementos.
    if elemento == "estado avatar":

        dias_treino = 30

        print("\nAang já domina os 4 elementos!")
        print(f"O treinamento do Estado Avatar levará {dias_treino} dias.")

        # Verifica se existem dias suficientes para o treinamento
        if tempo >= dias_treino:

            resposta = input("Deseja iniciar o treinamento do Estado Avatar? (sim/nao) ")

            if resposta == "sim":

                # Desconta os dias utilizados no treinamento
                tempo -= dias_treino

                dominou_estado_avatar = True

                print("Aang dominou o Estado Avatar!")
                print(f"Dias restantes: {tempo}")

            else:

                # Encerra a jornada caso o jogador não queira
                # aprender o Estado Avatar.
                print("Aang decidiu não treinar o Estado Avatar.")
                continuar_jornada = False

        else:

            print("Aang não tem dias suficientes para dominar o Estado Avatar.")
            continuar_jornada = False



    # 5. VIAGEM ATÉ A NAÇÃO DO ELEMENTO DESEJADO

    else:

        dias_viagem = 0

        # Define o tempo de viagem de acordo com a localização
        # atual de Aang e a nação que ele deseja visitar.

        if nacao_atual == "agua":

            if elemento == "terra":
                dias_viagem = 10
            elif elemento == "fogo":
                dias_viagem = 20
            elif elemento == "ar":
                dias_viagem = 15

        elif nacao_atual == "terra":

            if elemento == "agua":
                dias_viagem = 10
            elif elemento == "fogo":
                dias_viagem = 10
            elif elemento == "ar":
                dias_viagem = 15

        elif nacao_atual == "fogo":

            if elemento == "agua":
                dias_viagem = 20
            elif elemento == "terra":
                dias_viagem = 10
            elif elemento == "ar":
                dias_viagem = 15

        elif nacao_atual == "ar":

            if elemento == "agua":
                dias_viagem = 15
            elif elemento == "terra":
                dias_viagem = 15
            elif elemento == "fogo":
                dias_viagem = 15

        print(f"\nA viagem até a nação {elemento} levará {dias_viagem} dias.")

        # Verifica se Aang tem tempo para realizar a viagem
        if tempo >= dias_viagem:

            # Desconta os dias da viagem
            tempo -= dias_viagem

            # Atualiza a localização de Aang
            nacao_atual = elemento

            print(f"Aang chegou à nação {nacao_atual}!")
            print(f"Dias restantes: {tempo}")


          
            # 6. PROCURA POR UM DOBRADOR DISPOSTO A TREINAR AANG
           

            # A afinidade começa em zero para que o primeiro
            # treinador seja procurado.
            afinidade = 0

            # Enquanto Aang não encontrar um mestre compatível
            # e ainda tiver dias disponíveis, continuará procurando.
            while tempo > 0 and afinidade < 50:

                # Sorteia quantos dias Aang demora para encontrar
                # um dobrador disposto a ensiná-lo.
                dias_procura = random.randint(1, 10)

                print("\nAang está procurando um dobrador disposto a treiná-lo.")
                print(f"Ele levará {dias_procura} dias para encontrar um treinador.")

                # Verifica se existem dias suficientes para procurar
                if tempo >= dias_procura:

                    # Desconta os dias utilizados na procura
                    tempo -= dias_procura

                    print(f"Dias restantes: {tempo}")

                    # Sorteia a afinidade entre Aang e o treinador
                    afinidade = random.randint(1, 100)

                    print(f"A afinidade de Aang com o treinador é {afinidade}%.")

                    # Se a afinidade for menor que 50,
                    # Aang precisa procurar outro treinador.
                    if afinidade < 50:

                        print("Aang não tem afinidade com esse mestre.")
                        print("Vamos procurar outro treinador!")

                    else:

                        print("Aang encontrou um mestre com quem tem afinidade!")

                else:

                    print("Não há dias suficientes para encontrar outro treinador.")

                    # Zera o tempo para encerrar a jornada
                    tempo = 0


           
            # 7. DEFINIÇÃO DO TEMPO DE APRENDIZADO
            

            # Só inicia o cálculo do treinamento se Aang
            # encontrou um treinador compatível e ainda tem dias.
            if afinidade >= 50 and tempo > 0:

                # A água possui uma dificuldade menor,
                # pois Aang tem facilidade para aprender esse elemento.
                if elemento == "agua":

                    dias_treino = random.randint(20, 40)

                # A terra possui uma dificuldade maior,
                # exigindo mais tempo de treinamento.
                elif elemento == "terra":

                    dias_treino = random.randint(50, 80)

                # O ar possui uma dificuldade intermediária.
                elif elemento == "ar":

                    dias_treino = random.randint(30, 50)

                # A dificuldade do fogo depende da afinidade
                # que Aang possui com seu mestre.
                elif elemento == "fogo":

                    if afinidade >= 80:
                        dias_treino = random.randint(20, 35)

                    elif afinidade >= 65:
                        dias_treino = random.randint(35, 50)

                    else:
                        dias_treino = random.randint(50, 80)

                print(f"\nO treinamento de {elemento} levará {dias_treino} dias.")

                # Verifica se Aang possui dias suficientes
                # para concluir o treinamento.
                if tempo >= dias_treino:

                    resposta = input("Deseja iniciar esse treinamento? (sim/nao) ")

                    if resposta == "sim":

                        # Desconta os dias do treinamento
                        tempo -= dias_treino

                        # Marca o elemento como dominado
                        if elemento == "agua":
                            dominou_agua = True

                        elif elemento == "terra":
                            dominou_terra = True

                        elif elemento == "fogo":
                            dominou_fogo = True

                        elif elemento == "ar":
                            dominou_ar = True

                        print(f"\nParabéns! Aang dominou o elemento {elemento}!")
                        print(f"Dias restantes: {tempo}")

                    else:

                        # Permite que o jogador escolha outro elemento
                        # na próxima repetição do loop principal.
                        print("Aang decidiu não iniciar esse treinamento.")

                else:

                    print("Aang não tem dias suficientes para concluir o treinamento.")
                    print(f"Ele precisa de {dias_treino} dias, mas só tem {tempo} dias.")

        else:

            print("Aang não tem dias suficientes para chegar à nação desejada.")

            # Encerra a jornada porque não há tempo para a viagem
            tempo = 0



# 8. RESULTADO FINAL DA JORNADA E LUTA CONTRA OZAI

print("\n========== RESULTADO DA JORNADA ==========")

# PRIMEIRA POSSIBILIDADE:
# Aang dominou os quatro elementos e também o Estado Avatar.
# Portanto, está preparado para enfrentar Ozai e vencer.
if dominou_ar == True and dominou_agua == True and dominou_terra == True and dominou_fogo == True and dominou_estado_avatar == True:

    print("Aang dominou os 4 elementos e o Estado Avatar!")
    print("Ele está pronto para enfrentar o Senhor Ozai!")
    print("Aang derrotou o Senhor Ozai e salvou o mundo!")


# SEGUNDA POSSIBILIDADE:
# Aang dominou os quatro elementos, mas não conseguiu
# dominar o Estado Avatar. Ele enfrenta Ozai, mas perde.
elif dominou_ar == True and dominou_agua == True and dominou_terra == True and dominou_fogo == True:

    print("Aang dominou os 4 elementos, mas não conseguiu dominar o Estado Avatar.")
    print("Aang enfrentou o Senhor Ozai, mas perdeu!")
    print("O mundo foi destruído!")


# TERCEIRA POSSIBILIDADE:
# Aang não conseguiu dominar os quatro elementos
# antes da chegada do meteoro.
else:

    print("Aang não conseguiu dominar os 4 elementos a tempo.")
    print("Ele não está preparado para enfrentar o Senhor Ozai.")
    print("O mundo foi destruído!")


# Mostra quantos dias sobraram ao final da jornada
print(f"Dias restantes até o meteoro: {tempo}")