"Escribir una clase Personaje que contenga los atributos vida, posicion y velocidad, "
"y los métodos recibir_ataque, que reduzca la vida según una cantidad recibida y "
"lance una excepción si la vida pasa a ser menor o igual que cero, y mover que reciba una dirección y "
"se mueva en esa dirección la cantidad indicada por velocidad."
"-Escribir una clase Soldado que herede de Personaje, y agregue el atributo ataque y" 
"el método atacar, que reciba otro personaje, al que le debe hacer el daño indicado por el atributo ataque."
"-Escribir una clase Campesino que herede de Personaje, y agregue el atributo cosecha y "
"el método cosechar, que devuelva la cantidad cosechada"

class PersonajeMuerto(Exception):
    pass


class Personaje:
    def __init__(self, vida, posicion, velocidad):
        self.vida = vida
        self.posicion = posicion  
        self.velocidad = velocidad

    def recibir_ataque(self, daño):
        self.vida -= daño
        if self.vida <= 0:
            raise PersonajeMuerto("El personaje murió")

    def mover(self, direccion):
        if direccion == "arriba":
            self.posicion["y"] += self.velocidad
        elif direccion == "abajo":
            self.posicion["y"] -= self.velocidad
        elif direccion == "derecha":
            self.posicion["x"] += self.velocidad
        elif direccion == "izquierda":
            self.posicion["x"] -= self.velocidad
        else:
            print("Dirección inválida")

        print(f"Nueva posición: {self.posicion}")


class Soldado(Personaje):
    def __init__(self, vida, posicion, velocidad, ataque):
        Personaje.__init__(self, vida, posicion, velocidad)  
        self.ataque = ataque

    def atacar(self, otro):
        otro.recibir_ataque(self.ataque)


class Campesino(Personaje):
    def __init__(self, vida, posicion, velocidad, cosecha):
        Personaje.__init__(self, vida, posicion, velocidad) 
        self.cosecha = cosecha

    def cosechar(self):
        return self.cosecha