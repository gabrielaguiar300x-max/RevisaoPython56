frase = str(input("Digite uma palavra: ")).strip()
tamanho = len(frase)
contador = frase.lower().count("a")
primeiro_a = frase.lower().find("a") +1
ultimo_a = frase.lower().find("a") +1
print(f" {frase} tem {tamanho} letras à letra 'a 'aparece {contador} vezes à posição do primeiro 'a' é: {primeiro_a} e do último é: {ultimo_a}")