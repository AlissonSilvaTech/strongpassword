import random
import string

def gerar_senha(tamanho):
    letras = string.ascii_letters
    numeros = string.digits
    simbolos = string.punctuation

    senha = []
    if tamanho >= 3:
        senha = [random.choice(letras), random.choice(numeros), random.choice(simbolos)]
        todos = letras + numeros + simbolos
        senha += random.choices(todos, k=tamanho-3)
    else:
        todos = letras + numeros + simbolos
        senha = random.choices(todos, k=tamanho)

    random.shuffle(senha)
    return ''.join(senha)

# Entrada do usuário
while True:
    try:
        tamanho = int(input("Digite o tamanho da senha (1 a 50): "))
        if 1 <= tamanho <= 50:
            break
        else:
            print("Escolha um número entre 1 e 50.")
    except ValueError:
        print("Digite um número válido.")

senha_gerada = gerar_senha(tamanho)
print("Senha gerada:", senha_gerada)
