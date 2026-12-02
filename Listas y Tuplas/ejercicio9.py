palabra = input("Introduzca una palabra: ")
a = e = i = o = u = 0

for letra in palabra:
    if letra == "a" or letra=="A" or letra=="á" or letra=="Á":
        a=a+1
    elif letra == "e" or letra=="E" or letra=="é" or letra=="É":
        e=e+1
    elif letra == "i" or letra=="I" or letra=="í" or letra=="Í":
        i=i+1
    elif letra == "o" or letra=="O" or letra=="ó" or letra=="Ó":
        o=o+1
    elif letra == "u" or letra=="U" or letra=="ú" or letra=="Ú":
        u=u+1

print(f"Cantidad de As: {a}. \nCantidad de Es: {e}. \nCantidad de Is: {i}. \nCantidad de Os: {o}. \nCantidad de Us: {u}.")