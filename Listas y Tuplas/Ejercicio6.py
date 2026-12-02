asignaturas = ["Matemáticas", "Física", "Química", "Historia", "Lengua"]
notas = []
asignaturas2 = asignaturas

contadorDePopeos=0

for i in range (0,len(asignaturas)):
    i=i-contadorDePopeos
    nota = int(input(f"Introduzca la nota de {asignaturas[i]}: "))
    if nota >= 5:
        asignaturas.pop(i)
        contadorDePopeos=contadorDePopeos+1
    else:
        notas.append(nota)

for i in range (0, len(asignaturas)):
    print(f"Asignatura suspendida: {asignaturas[i]}; con nota: {notas[i]}.")
