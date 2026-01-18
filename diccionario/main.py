#Diciionario
a={}
print(a)

a={
    "Nombre": "Einstein",
    "Edad": "70",
    "Domicilio": "AV. La Palma 125",
    "Telefono": "4271453034"
}

print(a)

#Modificar un valor del diccionario
a["Edad"]=66
print(a)

#Borrar el elemento del diccionario
#del a["edad"]
print(a)
a.pop("Nombre")#Borramos los elementos que damos como parametro
print("Borra Nombre",a)
a.popitem()#Borra el Ultimo Elemento
print("Borra el Ultimo elemento",a)


#Agregar al Diccionario
a["Titulo"]="Ing. Fisica"
print(a)

a.keys()#ENTREGA LAS CLAVES
a.values()#ENTREGA LOS VALORES
a.items()#ENTREGA CLAVE - VALOR

#print(a.keys())
for clave in a.keys():
    print(clave)

for valor in a.values():
    print(valor)

for clave, valor in a.items():
    print(clave," - ", valor)


b=[
    {"Nombre": "Einstein",
    "Edad": "70",
    "Domicilio": "AV. La Palma 125",
    "Telefono": "4271453034"},
    {"Nombre": "Newton",
    "Edad": "50",
    "Domicilio": "AV. La Palma 125",
    "Telefono": "4271452526"},
]

#Agregar un Diccionario mas a la lista
b.append({
    "Nombre": "Galileo",
    "Edad": "86",
    "Domicilio": "AV. Central 100",
    "Telefono": "4274279999"
})
print(b)

#Agregar un Elemento a Newton
b[1]["Titulo"] = "Fisico"
print(b)

#Borrar el Ultimo Elemento del arreglo
b.pop()
print(b)

#Modificar la Edad de Einstein
b[0]["Edad"]=76
print(b)

#Motrar el Segundo Telefono de Einstein
print(b[0]["Telefono"])