#crear una funcion que de forma aleatoria crea una lista de N notas y devuelva esa lista

import random

def crear_lista_notas(cantidadNotas):
    notas=[]
    for _ in range(cantidadNotas):
        #nota=random.randint(1,5)
        notas.append(random.randint(1,5))
    return notas

resultado=crear_lista_notas(100)
print(resultado)
