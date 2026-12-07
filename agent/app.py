from contextlib import closing
import sqlite3


def fazer_login(usuario, senha):
    with closing(sqlite3.connect("banco_de_dados.db")) as conexao:
        cursor = conexao.execute(
            "SELECT 1 FROM usuarios WHERE username = ? AND password = ? LIMIT 1",
            (usuario, senha),
        )
        resultado = cursor.fetchone()

    if resultado:
        return "Acesso Permitido!"
    return "Acesso Negado."