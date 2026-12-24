from game.main import Usuarios
import sqlite3

# Começo
"""
Recebe os valores e os dados e organiza a tabela de acordo com informações entregadas.
Recebe dados sobre o poder e atributos de cada jogador
"""

# Cria um atalho se não existir
con = sqlite3.connect("game/database/CadastroUSU/basedata.db")

cursor = con.cursor("""CREATE TABLE IF NOT EXISTS basedata (
        id INTEGER NOT FULL PRIMARY KEY AUTOINCREMENT,
        nome TEXT NOT FULL,
    )""")