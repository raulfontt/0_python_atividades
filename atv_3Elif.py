# Dados do candidato
canditado = input("Digite seu nome: ")
idade = int(input("Digite sua idade: "))
experiencia = input("Você tem experiência? (sim/nao): ")
ant_criminais = input("Possui antecedentes criminais? (sim/nao): ")
ensino_superior = input("Possui ensino superior? (sim/nao): ")
indicacao = input("Você foi indicado por alguém da empresa? (sim/nao): ")

# Avaliação do candidato
if experiencia == "nao" and (ensino_superior == "sim" or indicacao == "sim") and ant_criminais == "nao":
    print("Candidato aprovado para entrevista.")
elif idade > 18 and experiencia == "sim" and ant_criminais == "nao":
    print("Candidato contratado")
else:
    print("Candidato rejeitado.")








"""Vamos desenvolver um sistema para avaliar candidatos para uma vaga de emprego. O candidato só será contratado se:
Tem mais de 18 anos e
Tem experiência na área e
Não possui antecedentes criminais
Se o candidato não tem experiência, mas tem pelo menos ensino superior completo ou foi indicado por alguém da empresa e não tem antecedentes então será chamado para uma entrevista.
Em todos os outros casos, o candidato será rejeitado."""