

class Usuario:
    def __init__(self, nombre, apellido):
        self.nombre = nombre
        self.apellido = apellido

    def describir_usuario(self):
        print(self.nombre, self.apellido)

    def saludar_usuario(self):
        print("Hola", self.nombre)
class Admin(Usuario):
    def __init__(self, nombre, apellido, privilegios):
        super().__init__(nombre, apellido)
        self.privilegios = privilegios

    def mostrar_privilegios(self):
        print(self.privilegios)
    
