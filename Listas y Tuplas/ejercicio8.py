palabra=input("Inserte un palabra: ")
reves = palabra[::-1]
print("La palabra es un palíndromo." if palabra==reves else "No es un palíndromo.")