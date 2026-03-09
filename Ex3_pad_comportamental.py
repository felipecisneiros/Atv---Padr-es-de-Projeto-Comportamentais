# Interface do Mediator
class Mediator:
    def enviar(self, mensagem, usuario):
        pass


# Mediador concreto
class Chat(Mediator):
    def __init__(self):
        self.usuarios = []

    def adicionar_usuario(self, usuario):
        self.usuarios.append(usuario)

    def enviar(self, mensagem, usuario):
        for u in self.usuarios:
            if u != usuario:
                u.receber(mensagem)


# Classe Colleague
class Usuario:
    def __init__(self, nome, chat):
        self.nome = nome
        self.chat = chat
        chat.adicionar_usuario(self)

    def enviar(self, mensagem):
        print(self.nome, "enviou:", mensagem)
        self.chat.enviar(mensagem, self)

    def receber(self, mensagem):
        print(self.nome, "recebeu:", mensagem)


# Uso
chat = Chat()

u1 = Usuario("Felipe", chat)
u2 = Usuario("Ana", chat)
u3 = Usuario("Carlos", chat)

u1.enviar("Olá pessoal!")