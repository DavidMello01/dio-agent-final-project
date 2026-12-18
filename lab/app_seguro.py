"""LABORATÓRIO - versão corrigida: consulta parametrizada.
Em app real, a senha também deve ser guardada com hash (bcrypt/argon2), não em texto puro."""
import sqlite3


def criar_banco():
    con = sqlite3.connect(":memory:")
    con.execute("CREATE TABLE usuarios (usuario TEXT, senha TEXT)")
    con.execute("INSERT INTO usuarios VALUES ('admin', 'segredo123')")
    return con


def login(con, usuario, senha):
    # CORREÇÃO: os valores vão separados do comando SQL (placeholders ?).
    sql = "SELECT * FROM usuarios WHERE usuario = ? AND senha = ?"
    return con.execute(sql, (usuario, senha)).fetchone() is not None


if __name__ == "__main__":
    con = criar_banco()
    usuario = input("Usuário: ")
    senha = input("Senha: ")
    print("Login OK" if login(con, usuario, senha) else "Login negado")
