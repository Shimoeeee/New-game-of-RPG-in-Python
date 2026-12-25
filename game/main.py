"""
Arquivo onde o jogo rodará
"""

# Criação da database dos usuarios

class Usuarios:
    """
    Recebe o nome de cada jogador e guarda em uma lista, depois será organizada em colunas (base de dados) e cada nome terá um id automatico.
    Será feito no arquivo tabela.py: game/database/tabela.py e será redirecionado para o arquivo .db
    """

    def __init__(self):     # Toda vez que a classe for iniciada, inicia a base de dados e outras ações.
        self.database = []  # Recebera o nome de cada jogador, será preenchido depois com dicionarios

    def usuario1(self):     # Versão aprovada
        self.nome = input("Nome: ")
        self.name = {"Nome Usuario 1": self.nome}  # Adiciona o nome digitado pelo o usuário para o name que é != de self.nome, que será adicionado ao ponto de data base
        self.database.append(self.name)  # Adiciona ao ponto de data base
        return "Enviado!"
        

    def usuario2(self):
        self.nome = input("Nome: ")
        self.name = {"Nome Usuario 2": self.nome}
        self.database.append(self.name)
        return "Enviado!"
        
    
    def usuario3(self):
        self.nome = input("Nome: ")
        self.name = {"Nome Usuario 3": self.nome}
        self.database.append(self.name)
        return "Enviado!"


    def __str__(self):
        return f"Data base: {self.database}" # Retorna a lista, database, com todas as informações inicializadas.

# Mudar a configuração de toda vez que a lista for chamada, ela passe um valor que não aparece dicionarios e etc....

j1 = Usuarios()
print(j1.usuario1())
print(j1.usuario2())
print(j1.usuario3())
print(j1)

# Definir como será contruido a classe de escolher personagem e etc...
# Definir personagens e etc....