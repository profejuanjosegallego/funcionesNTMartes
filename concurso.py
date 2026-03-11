#crear una lista de 200 notas 
#En python debo usar liberias para facilitar mi trabojo
import random
numeroAletorio=random.randint(1,5)
print(f"El numero aleatorio es: {numeroAletorio}")
notas=[]
for i in range(5):
    nota=random.randint(1,5)
    #como agrego un elemento a una lista 
    notas.append(nota)
print(notas)

#Probando los metodos de las litas (list methodos)
#notas.insert(0,45) #inserta en la posicion 2 el numero 4
#notas.remove(1) #remueve el primer valor que encuentra de la lista 
#notas.pop(0) #Elimina un valor por el numero de indice de la lista 
#notas.sort(reverse=True) #Ordena de memnor a mayor por defecto, reverse lo ordena de mayor a menor 
#print(notas)
#valor=notas.index(45) #Muestra la posicion del valor dado 
notas.clear() #limpia la lista completa 

