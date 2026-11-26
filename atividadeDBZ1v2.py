
# Descreva o programa
"""Programa para simular a busca por esferas do dragão.
O guerreiro informa seu nome, suas esferas e seu ki.
O programa calcula o custo da busca e verifica o resultado.
"""

# Dados do guerreiro
nome = input("Digite o nome do guerreiro: ")
ki = float(input("Quanto ki você tem? "))
radar = input("Você está com o Radar do Dragão? (sim/nao): ")
esferas_encontradas = int(input("Quantas esferas você já encontrou? "))

if esferas_encontradas > 7:
    print("Máximo igual a 7.")
    esferas_encontradas = 7
elif esferas_encontradas < 0:
    print("Mínimo igual a 0.")
    esferas_encontradas = 0

# Calculando esferas faltantes
esferas_faltantes = 7 - esferas_encontradas

# Definindo o custo de cada esfera
custo1 = 1000
custo2 = 2000
custo3 = 3000
custo4 = 4000
custo5 = 5000
custo6 = 6000
custo7 = 7000

# Redução do gasto com o Radar do Dragão
if radar == "sim":
    custo1 = custo1 / 2
    custo2 = custo2 / 2
    custo3 = custo3 / 2
    custo4 = custo4 / 2
    custo5 = custo5 / 2
    custo6 = custo6 / 2
    custo7 = custo7 / 2

# Simulação da busca por mais esferas

if esferas_faltantes > 0 and ki >= custo1:
    esferas_encontradas += 1
    esferas_faltantes -= 1
    ki -= custo1
    print("Encontrou uma esfera nova.")

if esferas_faltantes > 0 and ki >= custo2:
    esferas_encontradas += 1
    esferas_faltantes -= 1
    ki -= custo2
    print("Encontrou uma esfera nova.")

if esferas_faltantes > 0 and ki >= custo3:
    esferas_encontradas += 1
    esferas_faltantes -= 1
    ki -= custo3
    print("Encontrou uma esfera nova.")

if esferas_faltantes > 0 and ki >= custo4:
    esferas_encontradas += 1
    esferas_faltantes -= 1
    ki -= custo4
    print("Encontrou uma esfera nova.")

if esferas_faltantes > 0 and ki >= custo5:
    esferas_encontradas += 1
    esferas_faltantes -= 1
    ki -= custo5
    print("Encontrou uma esfera nova.")

if esferas_faltantes > 0 and ki >= custo6:
    esferas_encontradas += 1
    esferas_faltantes -= 1
    ki -= custo6
    print("Encontrou uma esfera nova.")

if esferas_faltantes > 0 and ki >= custo7:
    esferas_encontradas += 1
    esferas_faltantes -= 1
    ki -= custo7
    print("Encontrou uma esfera nova.")

# Verifica se o guerreiro tem ki suficiente
if esferas_faltantes > 0:
    print("KI insuficiente para encontrar as próximas esferas.")

# Verifica o destino da busca
if esferas_encontradas == 7:
    print("Shenlong foi invocado!")
elif esferas_encontradas >= 4 and esferas_encontradas < 7:
    print("A busca continua!")
elif esferas_encontradas < 4 and esferas_encontradas > 0:
    print("Você perdeu as esferas e precisa recomeçar.")
    esferas_encontradas = 0
else:
    print("Você não encontrou nenhuma esfera.")

# Verifica o ki restante
if ki > 0:
    print("Você ainda tem energia!")
else:
    print("Você ficou exausto!")

# Relatório final
print(f"\nRelatório final do guerreiro {nome}:")
print(f"Total de esferas: {esferas_encontradas}")
print(f"Ki restante: {ki}")



"""Escreva um programa Python que faça o seguinte:

- Apresente o programa. No início do arquivo, descreva em poucas linhas o que ele faz.
- Pergunte os dados do guerreiro. Peça ao usuário o nome do guerreiro, quantas esferas ele já encontrou (um número inteiro) e quanto ki ele tem (um número com casa decimal).
- Pergunte se o guerreiro está com o Radar do Dragão.
- Simule a busca por mais esferas: Faça um cálculo de que para cada esfera nova que ele precisa capturar, ele vai ter que gastar mais KI (EX: já tem 4 e precisa de mais 3: a 1a custa 1000, a 2a custa 2000 e a 3a custa 3000 ) (Se ficar dificil demais, pode só multiplicar a quantidade de esferas faltantes por um valor fixo)
- Redução do gasto de ki: use uma divisão para reduzir esse gasto pela metade se o usuário tiver o Radar do Dragão.
- Decida o destino da busca. Compare a quantidade final de esferas e mostre uma mensagem diferente para cada situação:
- todas as 7 esferas reunidas: Shenlong é invocado;
- menos de 7 esferas, mas pelo menos 4: a busca continua;
- menos de 4 esferas: o guerreiro perdeu as esferas no meio do caminho, precisa recomeçar.
- Verifique o ki restante. Se o ki restante for diferente de zero, mostre que o guerreiro ainda tem energia. Se for igual a zero, mostre que ele ficou exausto.
- Mostre o relatório final. Exiba uma frase formatada com o nome do guerreiro, o total de esferas e o ki restante."""