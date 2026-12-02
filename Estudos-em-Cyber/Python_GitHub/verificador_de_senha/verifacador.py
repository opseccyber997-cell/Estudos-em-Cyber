senhas_comuns = ["12345678", "87654321", "senha123!", "admin123", "admin", "senha"]
senha_user = input("Digite sua senha: ")
tamanho_min = len(senha_user) >= 8
tem_maiuscula = any(c.isupper() for c in senha_user)
tem_minuscula = any(c.islower() for c in senha_user)
tem_numero = any(c.isdigit() for c in senha_user)
tem_simbolos = "!" in senha_user or "@" in senha_user or "#" in senha_user or "*" in senha_user
eh_comum = senha_user.lower() in senhas_comuns
n_tamanho = "Precisa conter 8 caracteres ou mais"
n_maiuscula = "Precisa conter letras maiusculas"
n_minuscula = "Precisa conter letra minusculas"
n_numero = "Precisa no minímo conter um número"
n_simbolos = "Precisa pelo menos conter um símbolo (!, @, #, *)"

regras = [tamanho_min, tem_maiuscula, tem_minuscula, tem_numero, tem_simbolos]
pontuacao = 0

if senha_user == "":
    print("Você não digitou nada.")
    quit()

for regra in regras:
    if regra == True:
        pontuacao = pontuacao + 1

if eh_comum:
    pontuacao = 0

if pontuacao <= 2:
    print('Sua senha é Fraca!')
elif pontuacao <= 4:
    print("Sua senha é Média!")
elif pontuacao == 5:
    print("Sua senha é Forte!")

if tamanho_min == False:
    print(f"Falta: {n_tamanho}")
if tem_maiuscula == False:
    print(f"Falta: {n_maiuscula}")
if tem_minuscula == False:
    print(f"Falta: {n_minuscula}")
if tem_numero == False:
    print(f"Falta: {n_numero}")
if tem_simbolos == False:
    print(f"Falta: {n_simbolos}")
if eh_comum:
    print("Sua senha é comum!")