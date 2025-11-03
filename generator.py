import random
import string

print("🔐 Gerador de Senhas Seguras 🔐")

# Pede o tamanho da senha
tamanho = int(input("Digite o tamanho da senha: "))

# Define os tipos de caracteres
letras = string.ascii_letters
numeros = string.digits
simbolos = string.punctuation

# Junta todos os tipos
todos = letras + numeros + simbolos

# Gera a senha
senha = "".join(random.sample(todos, tamanho))

print(f"\nSua senha gerada é: {senha}")
