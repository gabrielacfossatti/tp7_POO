"Privilegios: Escriba una clase Privilegios."
" La clase debería tener un atributo, privilegios, "
"que almacene una lista de strings con los privilegios de manera similar a la del ejercicio 7. "
"Mueva el método mostrar_privilegios() de ese ejercicio a esta clase, "
"y haga que una instancia de esta clase sea un atributo de la clase Admin. "
"Cree una nueva instancia de Admin y use el método para mostrar privilegios."


class Usuario:
    def __init__(self, nombre, apellido):
        self.nombre = nombre
        self.apellido = apellido

    def describir_usuario(self):
        print(f"Usuario: {self.nombre} {self.apellido}")

    def saludar_usuario(self):
        print(f"Hola, {self.nombre}!")

class Privilegios:
    def __init__(self, privilegios):
        self.privilegios = privilegios

    def mostrar_privilegios(self):
        print("Privilegios del administrador:")
        for p in self.privilegios:
            print(f"- {p}")

class Admin(Usuario):
    def __init__(self, nombre, apellido, privilegios):
        super().__init__(nombre, apellido)
        self.privilegios = Privilegios(privilegios)