"""LABORATÓRIO - código PROPOSITALMENTE VULNERÁVEL (SQL Injection).
Uso exclusivo para estudo, na sua própria máquina. Nunca publique como app real."""
import sqlite3


def criar_banco():
    con = sqlite3.connect(":memory:")
    con.execute("CREATE TABLE usuarios (usuario TEXT, senha TEXT)")
    con.execute("INSERT INTO usuarios VALUES ('admin', 'segredo123')")
    return con


def login(con, usuario, senha):
    # FALHA: o SQL é montado juntando o texto digitado pela pessoa.
    sql = f"SELECT * FROM usuarios WHERE usuario = '{usuario}' AND senha = '{senha}'"
    return con.execute(sql).fetchone() is not None


if __name__ == "__main__":
    con = criar_banco()
    usuario = input("Usuário: ")
    senha = input("Senha: ")
    print("Login OK" if login(con, usuario, senha) else "Login negado")
