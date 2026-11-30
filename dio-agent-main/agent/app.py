import sqlite3


def fazer_login(usuario, senha):
    conexao = sqlite3.connect("banco_de_dados.db")
    try:
        cursor = conexao.cursor()
        cursor.execute(
            "SELECT 1 FROM usuarios WHERE username = ? AND password = ?",
            (usuario, senha),
        )
        return "Acesso Permitido!" if cursor.fetchone() else "Acesso Negado."
    finally:
        conexao.close()
