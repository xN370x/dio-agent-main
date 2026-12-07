
import sqlite3
from getpass import getpass

conexao = sqlite3.connect(":memory:")
cursor = conexao.cursor()

cursor.execute("""
CREATE TABLE usuarios (
    id INTEGER PRIMARY KEY,
    usuario TEXT,
    senha TEXT
)
""")

cursor.execute("""
INSERT INTO usuarios (usuario, senha)
VALUES ('antonio', 'senha123')
""")

print("=== SISTEMA DE LOGIN SEGURO ===")

usuario = input("Usuário: ")
senha = getpass("Senha: ")

consulta = """
SELECT 1
FROM usuarios
WHERE usuario = ? AND senha = ?
"""

cursor.execute(consulta, (usuario, senha))
resultado = cursor.fetchone()

if resultado:
    print("\nLogin realizado com sucesso!")
else:
    print("\nUsuário ou senha incorretos.")

conexao.close()
