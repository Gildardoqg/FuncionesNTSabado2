#declarar una funcion que permita crear una lista de N estudiantes

def crear_lista_estudiantes(cantidadEstudiantes):
    estudiantes=[]
    for _ in range(cantidadEstudiantes):
        estudiante={}
        estudiante["id"]=input("id: ")
        estudiante["documento"]=input("documento: ")
        estudiante["nombres"]=input("nombres: ")
        estudiante["correo"]=input("correo: ")
        estudiante["telefono"]=input("telefono: ")
        estudiante["promedio"]=input("promedio: ")
        estudiante["semestre"]=input("semestre: ")
        estudiante["esBecado"]=input("estas becado?: ")

        estudiantes.append(estudiante)
    return estudiantes

#invocando la funcion
lista=crear_lista_estudiantes(1)
print(lista)