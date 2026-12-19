import sqlite3

conexao = sqlite3.connect(":memory:")

conexao.execute("CREATE TABLE usuarios (usuario TEXT, senha TEXT)")
conexao.execute("INSERT INTO usuarios VALUES ('ana', 'teste123')")
conexao.execute("INSERT INTO usuarios VALUES ('bruno', 'senha456')")
conexao.commit()


def login(usuario, senha):
    consulta = "SELECT * FROM usuarios WHERE usuario = ? AND senha = ?"
    resultado = conexao.execute(consulta, (usuario, senha)).fetchone()
    return resultado is not None


if __name__ == "__main__":
    usuario = input("Usuário: ")
    senha = input("Senha: ")

    if login(usuario, senha):
        print("Login OK")
    else:
        print("Acesso negado")