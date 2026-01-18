print("Hola, mundo con python")
#LISTAS
#Declaracion e impresion de listas
a=[]
print(a)
a=["hola","buenos dias", "saludos"]
print(a)
print(a[1])

#Modificar elementos de una lista
a[0]="hello"
print(a)

#Agregar elementos a una lista al final
a.append("bon jorno")
print(a)

#Agregar elementos a una lista en una posicion especifica
a.insert(1,"hola")
print(a)

#Elimina el ultimoelementos de una lista
a.pop()
print(a)

#Elimina un elemento en una posicion especifica
a.remove("buenos dias")
print(a)

#Eliminar todos los elementos de una lista pero no la lista
a.clear()
print(a)