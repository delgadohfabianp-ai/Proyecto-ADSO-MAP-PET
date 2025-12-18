from controladores.controlador import Controlador

def menu():
    print("\n=== MAP-PET ===")
    print("1. Registrar cliente")
    print("2. Registrar mascota")
    print("3. Registrar producto")
    print("4. Listar clientes")
    print("5. Listar mascotas")
    print("6. Listar productos")
    print("7. Salir")

controlador = Controlador()

while True:
    menu()
    opcion = input("Seleccione una opción: ")

    if opcion == "1":
        id_cliente = input("ID cliente: ")
        nombre = input("Nombre: ")
        telefono = input("Teléfono: ")
        controlador.agregar_cliente(id_cliente, nombre, telefono)
        print("Cliente registrado ✔️")

    elif opcion == "2":
        nombre = input("Nombre de la mascota: ")
        especie = input("Especie: ")
        edad = input("Edad: ")
        id_cliente = input("ID del cliente: ")
        controlador.agregar_mascota(nombre, especie, edad, id_cliente)
        print("Mascota registrada ✔️")

    elif opcion == "3":
        nombre = input("Nombre del producto: ")
        precio = float(input("Precio: "))
        controlador.agregar_producto(nombre, precio)
        print("Producto registrado ✔️")

    elif opcion == "4":
        print("\nClientes:")
        controlador.listar_clientes()

    elif opcion == "5":
        print("\nMascotas:")
        controlador.listar_mascotas()

    elif opcion == "6":
        print("\nProductos:")
        controlador.listar_productos()

    elif opcion == "7":
        print("Saliendo del sistema...")
        break

    else:
        print("Opción no válida ❌")
