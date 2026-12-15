def autenticar(usuario, senha):
    usuario_correto = "admin"
    senha_correta = "1234"

    if usuario == usuario_correto and senha == senha_correta:
        return True

    return False


print("=== SISTEMA DE LOGIN ===")

usuario = input("Digite seu usuário: ")
senha = input("Digite sua senha: ")

if autenticar(usuario, senha):
    print("Login realizado com sucesso!")
else:
    print("Usuário ou senha incorretos!")