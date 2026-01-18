from persona import Persona
class Empleado(Persona): # Clase que representa a un empleado, hereda de Persona
    def __init__(self, nombre, edad, puesto, salario): # Constructor de la clase
        super().__init__(nombre, edad) # Llamada al constructor de la clase base
        self.puesto = puesto # Atributo puesto
        self.salario = salario # Atributo salario

    def mostrar_datos(self): # Método para mostrar información del empleado
        return f"""
Nombre del empleado: {self.nombre}
Edad: {self.edad}
Puesto: {self.puesto}
Salario: {self.salario}

"""
    