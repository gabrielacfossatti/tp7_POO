"Usuarios: Cree una clase Usuario. "
"Cree también dos atributos nombre y apellido, así como otros atributos que típicamente se guardan en un perfil"
"de usuario. Escriba un método describir_usuario() que muestre un resumen de la información del usuario. "
"Escriba otro método saludar_usuario() que muestre un saludo personalizado al usuario."
"Cree varias instancias que representen distintos usuarios y llame ambos métodos para cada uno."

class Usuario:
    def __init__(self, nombre, apellido, edad, email, ciudad):
        self.nombre = nombre
        self.apellido = apellido
        self.edad = edad
        self.email = email
        self.ciudad = ciudad

    def describir_usuario(self):
        print("Perfil del usuario:")
        print(f"Nombre: {self.nombre}")
        print(f"Apellido: {self.apellido}")
        print(f"Edad: {self.edad}")
        print(f"Email: {self.email}")
        print(f"Ciudad: {self.ciudad}")

    def saludar_usuario(self):
        print(f"Hola {self.nombre}, ¡bienvenida/o! 👋")