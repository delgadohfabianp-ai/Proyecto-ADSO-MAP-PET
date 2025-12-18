class Mascota:
    def __init__(self, nombre, especie, edad, id_cliente):
        self.nombre = nombre
        self.especie = especie
        self.edad = edad
        self.id_cliente = id_cliente

    @property
    def __str__(self):
        return f"Mascota: {self.nombre} ({self.especie}), {self.edad} años - Cliente ID: {self.id_cliente}"
