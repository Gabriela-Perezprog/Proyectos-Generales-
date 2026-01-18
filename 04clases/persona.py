class Persona: # Clase que representa a una persona
    def __init__(self, nombre, edad): # Constructor de la clase
        self.nombre=nombre # Atributo nombre
        self.edad=edad # Atributo edad

    def saludar1(self): # Método para saludar
        return ("Hola mi nombre es", self.nombre, "y mi edad es ", self.edad)

    def saludar2(self): # Método para saludar
        return (f"Hola mi nombre es {self.nombre} y mi edad es {self.edad}")