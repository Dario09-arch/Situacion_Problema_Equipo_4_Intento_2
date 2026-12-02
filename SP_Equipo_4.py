# Situación problema: Inventarios
# Giro: Papelería
# Dario Salcido Morales A01615798
# Carlos Manuel Flores Salazar A01615647
# Mateo Palafox Salazar A01614342

nombres = ["Cuaderno", "Pluma", "Lapiz", "Goma", "Folder", "Calculadora"]
precios = [45.5, 8.0, 5.5, 6.0, 3.5, 250.0]
existencias = [40, 100, 120, 80, 150, 15]
vendidos = [0, 0, 0, 0, 0, 0]


def leer_entero(mensaje):
    entrada = input(mensaje)
    while not entrada.isdigit():
        print("Error: debes ingresar un numero entero valido.")
        entrada = input(mensaje)
    return int(entrada)


def mostrar_menu():
    print()
    print("         MENU ")
    print("1. Registrar una venta")
    print("2. Registrar llegada de articulos")
    print("3. Consultar inventario")
    print("4. Salir")


def mostrar_productos():
    print()
    print("Productos:")
    for i in range(len(nombres)):
        print(i + 1, "-", nombres[i], "- Precio: $", precios[i], "- Existencia:", existencias[i])


def elegir_producto():
    mostrar_productos()
    numero = leer_entero("Elige el numero del producto: ")
    while numero < 1 or numero > len(nombres):
        print("Ese producto no existe, intenta de nuevo.")
        numero = leer_entero("Elige el numero del producto: ")
    return numero - 1


def registrar_venta():
    print()
    print(" REGISTRAR VENTA ")
    pos = elegir_producto()
    cantidad = leer_entero("Cantidad a vender: ")

    if cantidad <= 0:
        print("Error: la cantidad debe ser mayor a cero.")
    elif cantidad > existencias[pos]:
        print("Error: no hay suficiente stock. Solo hay", existencias[pos])
    else:
        existencias[pos] = existencias[pos] - cantidad
        vendidos[pos] = vendidos[pos] + cantidad
        print("Venta registrada. Total a pagar: $", cantidad * precios[pos])


def registrar_llegada():
    print()
    print(" REGISTRAR LLEGADA DE ARTICULOS ")
    pos = elegir_producto()
    cantidad = leer_entero("Cantidad que llego: ")

    if cantidad <= 0:
        print("Error: la cantidad debe ser mayor a cero.")
    else:
        existencias[pos] = existencias[pos] + cantidad
        print("Listo. Nueva existencia de", nombres[pos], ":", existencias[pos])


def consultar_inventario():
    print()
    print(" INVENTARIO ")
    for i in range(len(nombres)):
        print("Producto:", nombres[i])
        print("  Precio: $", precios[i])
        print("  Existencia:", existencias[i])
        print("  Total vendido:", vendidos[i])


opcion = 0
while opcion != 4:
    mostrar_menu()
    opcion = leer_entero("Elige una opcion: ")

    if opcion == 1:
        registrar_venta()
    elif opcion == 2:
        registrar_llegada()
    elif opcion == 3:
        consultar_inventario()
    elif opcion == 4:
        print("Adios!")
    else:
        print("Opcion no valida, intenta de nuevo.")
