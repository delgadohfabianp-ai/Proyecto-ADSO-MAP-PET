from modelos.cliente import Cliente
from modelos.mascota import Mascota
from modelos.producto import Producto

class Controlador:
    def __init__(self):
        self.clientes = []
        self.mascotas = []
        self.productos = []

    # CLIENTES
    def agregar_cliente(self, id_cliente, nombre, telefono):
        cliente = Cliente(id_cliente, nombre, telefono)
        self.clientes.append(cliente)

    def listar_clientes(self):
        for c in self.clientes:
            print(c)

    # MASCOTAS
    def agregar_mascota(self, nombre, especie, edad, id_cliente):
        mascota = Mascota(nombre, especie, edad, id_cliente)
        self.mascotas.append(mascota)

    def listar_mascotas(self):
        for m in self.mascotas:
            print(m)

    # PRODUCTOS
    def agregar_producto(self, nombre, precio):
        producto = Producto(nombre, precio)
        self.productos.append(producto)

    def listar_productos(self):
        for p in self.productos:
            print(p)
