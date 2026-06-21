# =================================
# SISTEMA DE GESTION DE BIBLIOTECA
# =================================

Libros = []
Prestamos = []

# ===================
# REGISTRO DE LIBROS
# ===================
def Registrar_Libros():

    print("==============================================================")
    print("                     REGISTRO DE LIBROS                    ")
    print("==============================================================")
    print("")
    codigo = input("Ingrese el codigo del producto que deceas registrar: ")
    nombre = input("Ingrese el nombre del producto que deceas registrar: ")
    cantidad = int(input("Ingrese la cantidad del producto registrado: "))
    print("")
    print("==============================================================")

    # Tupla del producto
    libro = (codigo, nombre, cantidad)

    # Agregar a la lista
    Libros.append(libro)

    print("Libro regisrado correctamente.")
    print("")
    print("==============================================================")

# ========================================================
# GUERDAR INFORMACION DEL ESTUDIANTE Y DEL LIBRO PRESTADO
# ========================================================
def libros_prestados():

    print("==========================================")
    print("REGISTRAR EL NOMBRE DEL ESTUDIANTE Y GRADO")
    print("==========================================")
    print("")
    Nombre_Estudiante = input("Nombre del estudiante: ")
    Grado_Estudiante = input("Grado: ")
    print("")
    print("==========================================")
    
    print("===============================================")
    print("REGISTRAR EL LIBRO Y FECHA DE ENTREGA DEL LIBRO")
    print("===============================================")
    print("")
    Nombre_Libro = input("Nombre del libro: ")
    Fecha = input("Fecha: ")
    Fecha_Entrega = input("Fecha de entrega del libro: ")
    print("")
    print("==========================================")

    prestamo = (Nombre_Estudiante, Grado_Estudiante, Nombre_Libro, Fecha, Fecha_Entrega)

    Prestamos.append(prestamo)

    print("Datos Guardados correctamente.")