# ========================
#  CONTROL DE INVENTARIO
# ========================

productos = []

# =================================
# FUNCION PARA REGISTRAR PRODUCTOS
# =================================
def Registro_Productos():

    print("==============================================================")
    print("                     REGISTRO DE PRODUCTOS                    ")
    print("==============================================================")
    print("")
    codigo = input("Ingrese el codigo del producto que deceas registrar: ")
    nombre = input("Ingrese el nombre del producto que deceas registrar: ")
    precio = float(input("Ingrese el precio de producto registrado: "))
    cantidad = int(input("Ingrese la cantidad del producto registrado: "))
    print("")
    print("==============================================================")

    # Tupla del producto
    producto = (codigo, nombre, precio, cantidad)

    # Agregar a la lista
    productos.append(producto)

    print("Producto regisrado correctamente.")
    print("")
    print("==============================================================")

# ========================================
# MOSTRAR TODOS LOS PRODUCTOS REGISTRADOS
# ========================================
def Mostrar_Productos():

    print("====================")
    print("PRODUCTOS REGISTRADOS")
    print("====================")

    if len(productos) == 0:
        print("No se han registrado productos.")
    else:

        for producto in productos:

            print("==================")
            print("Codigo", producto[0])
            print("Nombre", producto[1])
            print("Precio $", producto[2])
            print("Stock", producto[3])
        
    print()

# ==============================
# FUNCION PARA BUSCAR PRODUCTOS
# ==============================
def Buscar_Producto():

    print("==================================================")
    print("             BUSCAR PRODUCTOS DESEADO             ")
    print("==================================================")

    nombre_producto = input("Ingrese el nombre del producto o codigo: ")

    encontrado = False

    for producto in productos:

        if (nombre_producto.lower() == producto[1].lower() or
            nombre_producto == producto[0]):

            print("===== PRODUCTO ENCONTRADO =====")
            print("Codigo", producto[0])
            print("Nombre", producto[1])
            print("Precio $", producto[2])
            print("Stock", producto[3])

            encontrado = True 

    if encontrado == False:
        print("Producto no encontrado")

    print()

# ===========================
# VALOR TOTAL DEL INVENTARIO
# ===========================
def Valor_Inventario():

    print("================================")
    print("VALOR DEL INVENTARIO ACTUALMENTE")
    print("================================")

    if len(productos) == 0:

            print("")
            print("=============================================")
            print("NO HAY NINGUN PRODUCTO REGISTRADO ACTUALMENTE")
            print("=============================================")

    else:

        Valor_Total = 0

        for producto in productos:

            Valor_Total += producto[2] * producto[3]

        print("========================================================")
        print("EL TOTAL DEL INVENTARIO ACTUALMENTE ES DE $", Valor_Total)
        print("========================================================")

    print()

# =================
# MENU DEL SISTEMA
# =================

opcion = 0

while opcion != 5:

    print("================================")
    print("       MENU DEL INVENTARIO      ")
    print("================================")
    print("")
    print("1. Registrar productos")
    print("2. Productos registrados")
    print("3. Buscar producto en especifico")
    print("4. Valor total del inventario")
    print("5. Salir")
    print("")
    print("================================")

    opcion = int(input("Seleccione la opcion  deseada: "))

    if opcion == 1:
        Registro_Productos()

    elif opcion == 2:
        Mostrar_Productos()

    elif opcion == 3:
        Buscar_Producto()

    elif opcion == 4:
        Valor_Inventario()

    elif opcion == 5:
        print("Saliendo del sistema...")
    else:
        print("Opcion invalida")