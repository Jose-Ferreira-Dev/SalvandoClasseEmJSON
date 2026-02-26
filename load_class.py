from save_class import Pessoa

import json

caminho = "savedClass.json"

dados = []
with open(caminho, "r", encoding="utf8") as arquivo:
    dados = json.load(arquivo)


def recarregar_pessoas(valores):
    for dados_pessoas in valores:
        pessoa = Pessoa(**dados_pessoas)  # Desempacota o dicionário

        print(f"Nome: {pessoa.nome}")
        print(f"Idade: {pessoa.idade}")
        print(f"Altura: {pessoa.altura}")
        print(f"Situação: Pessoa viva? {pessoa.viva}\n")


recarregar_pessoas(dados)

# Teria como fazer assim, mas ficaria muito manual e longo:

# p1 = Pessoa(**dados[0])

# print(f"Nome: {p1.nome}")
# print(f"Idade: {p1.idade}")
# print(f"Altura: {p1.altura}")
# # p1.morreu()
# print(f"Situação: Pessoa viva? {p1.viva}\n")

# p2 = Pessoa(**dados[1])

# print(f"Nome: {p2.nome}")
# print(f"Idade: {p2.idade}")
# print(f"Altura: {p2.altura}")
# print(f"Situação: Pessoa viva? {p2.viva}\n")
