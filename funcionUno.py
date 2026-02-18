#Funcion para crear una lista de diccionarios
def crear_lista_de_diccionarios(cantidadEstudiantes):
    estudiantes=[]
    for _ in range(cantidadEstudiantes):
        estudiante={}
        estudiante["id"]=input("id: ")
        estudiante["documento"]=input("documento: ")
        estudiante["esBecado"]=input("es becado?: ")
        estudiante["nombre"]=input("nombres: ")
        estudiantes.append(estudiante)
    return estudiantes