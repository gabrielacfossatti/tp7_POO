#TRABAJO PRACTICO 7: PROGRAMACION ORIENTADA A OBJETOS

from figuras import Rectangulo
from clase_de_mate import Mate
from restaurante import Restaurante, Heladeria
from personajes import Soldado, Campesino, PersonajeMuerto
from privilegios import Admin

print(" RECTANGULO ")
r = Rectangulo(4, 3)
print("Área:", r.area())

print(" MATE ")
m = Mate(3)
m.cebar()
m.beber()
m.cebar()
m.beber()
m.beber()
m.cebar()

print(" RESTAURANTE ")
res = Restaurante("La Esquina", "Comida casera")
res.describir_restaurante()
res.abrir_restaurante()

hel = Heladeria("Frosty", "Heladería", ["Chocolate", "Vainilla"])
hel.describir_restaurante()
hel.mostrar_sabores()

print("PERSONAJES")
soldado = Soldado(100, {"x": 0, "y": 0}, 5, 40)
campesino = Campesino(50, {"x": 10, "y": 10}, 2, 20)

soldado.mover("derecha")
try:
    soldado.atacar(campesino)
    soldado.atacar(campesino)
except PersonajeMuerto as e:
    print(e)

print(" ADMIN ")
admin = Admin("Gabi", "Fossatti", ["editar", "borrar", "banear"])
admin.describir_usuario()
admin.privilegios.mostrar_privilegios()