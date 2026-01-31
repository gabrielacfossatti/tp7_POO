"Una heladería es un tipo especial de restaurante."
" Cree una clase Restaurante, cuyo método __init__() guarde dos atributos: "
"restaurante_nombre y tipo_comida. Cree un método describir_restaurante() "
"que muestre estas piezas de información, y un método abrir_restaurante() "
"que muestre un mensaje indicando que el restaurante ahora está abierto. "
"Luego cree una clase Heladeria que herede de Restaurante, "
"y agregue a los existentes un atributo llamado sabores que almacene una lista de los "
"sabores de helado disponibles. Escriba también un método que muestre estos valores, "
"cree una instancia de la clase y llame al método."

class Restaurante:
    def __init__(self, nombre, tipo):
        self.restaurante_nombre = nombre
        self.tipo_comida = tipo

    def describir_restaurante(self):
        print(self.restaurante_nombre, self.tipo_comida)

    def abrir_restaurante(self):
        print("El restaurante está abierto")


class Heladeria(Restaurante):
    def __init__(self, nombre, tipo, sabores):
        Restaurante.__init__(self, nombre, tipo)
        self.sabores = sabores

    def mostrar_sabores(self):
        print(self.sabores)