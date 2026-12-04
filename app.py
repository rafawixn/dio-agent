import sqlite3


conexao = sqlite3.connect("usuarios.db")


conexao.execute("""
CREATE TABLE IF NOT EXISTS usuarios (
    id INTEGER PRIMARY KEY,
    usuario TEXT,
    senha TEXT
)
""")

conexao.commit()


conexao.execute(
    "INSERT INTO usuarios (usuario, senha) VALUES (?, ?)",
    ("aluno", "123456")
)

conexao.commit()

# Login com consulta parametrizada; SQL Injection corrigida nesta consulta
def login(usuario, senha):
    consulta = (
        "SELECT * FROM usuarios "
        "WHERE usuario = ? AND senha = ?"
    )

    resultado = conexao.execute(consulta, (usuario, senha)).fetchone()

    if resultado:
        print("Login realizado com sucesso!")
    else:
        print("Usuário ou senha incorretos.")

# Solicitando os dados
usuario = input("Digite seu usuário: ")
senha = input("Digite sua senha: ")

login(usuario, senha)

conexao.close()