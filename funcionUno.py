#Funcion para crear una lista de dicionarios, las funciones se ccrean con la palabra def
def crearListaDeDiccionarios(cantidadDeEstudiantes):
    estudiantes=[]
    for _ in range(cantidadDeEstudiantes):
        estudiante={}
        estudiante["id"]=input("id: ")
        estudiante["documento"]=input("Documento")
        estudiante["esBecado"]=input("Es becado?: ")
        estudiante["nombre"]=input("Nombres: ")
        estudiantes.append(estudiante)
    return estudiantes