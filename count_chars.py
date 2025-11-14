phrase = input("Insira uma frase: ")


words = phrase.split()
result = {}


for w in words:
    result [w] = len(w)


print(result)