import json


class Pessoa:
    def __init__(self, nome, idade, altura, viva=False):
        self.nome = nome
        self.idade = idade
        self.altura = altura
        self.viva = viva

    def prova_de_vida(self):
        print(f"A pessoa {self.nome} está viva!")
        self.viva = True
        return


p1 = Pessoa(nome="José", idade=23, altura=1.80, viva=False)
p1.prova_de_vida()
p2 = Pessoa(nome="Maria", idade=22, altura=1.76, viva=False)
p2.prova_de_vida()
p3 = Pessoa(nome="João", idade=89, altura=1.80, viva=False)

caminho = "savedClass.json"

dados = [p1.__dict__, p2.__dict__, p3.__dict__]


def dump():  # Apenas adiando a funcao dump(salvar) para que ela não seja executada ao rodar load_class
    with open(caminho, "w", encoding="utf8") as arquivo:
        json.dump(dados, arquivo, indent=2)
        print("Salvo com sucesso!")


if (
    __name__ == "__main__"
):  # Garante que o dump não seja executado em outro modulo a não ser esse aqui, pois em outros modulos ele deixa de ser o __main__
    dump()
