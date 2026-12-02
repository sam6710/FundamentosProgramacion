abecedario = ["a", "b", "c", "d", "e", "f", "g", "h", "i", "j", "k", "l", "m", "n", "ñ", "o", "p", "q", "r", "s", "t", "u", "v", "w", "x", "y", "z"]

for i in range(1, len(abecedario)+1):
    if i%3 == 0 and i != 0:
        abecedario[i-1]=''

for letra in abecedario:
    print(letra, end='')