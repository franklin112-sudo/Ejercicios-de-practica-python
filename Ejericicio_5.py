# ===================
# AGENTE DE CONTACTO
# ===================

contactos = []

# ================
# NUEVOS CONTACTOS
# ================
def nuevos_contactos():

    print("==============================================================")
    print("                     REGISTRO DE CONTACTOS                    ")
    print("==============================================================")
    print("")
    nombre = input("Ingrese el nombre completo de la persona: ")
    nuermo_celular = int(input("Ingrese el numero de telefono de la persona: "))
    print("")
    print("==============================================================")

    # Tupla del producto
    contacto = ( nombre, nuermo_celular)

    # Agregar a la lista
    contactos.append(contacto)

    print("Contacto regisrado correctamente.")
    print("")
    print("==============================================================")

# ==============================================
# BUSCAR LA IFORMACION DE LA PERSONA REGISTRADA
# ==============================================
def buscar_informacion():

    print("========================================================================")
    print("             BUSCAR INFORMACION DE LAS PERSONAS REGISTRADAS             ")
    print("========================================================================")

    nombre_persona = input("Ingrese el nombre completo de la persona: ")

    encontrado = False

    for contacto in contactos:

        if (nombre_persona.lower() == contacto[0].lower() or
            nombre_persona == contacto[1]):

            print("======= CONTACTO ENCONTRADO =======")
            print("Nombre", contacto[0])
            print("Numero de telefono +57", contacto[1])

            encontrado = True 

    if encontrado == False:
        print("Persona no registrada")

    print()

# ==============================
# MOSTRAR LA LISTA DE CONTACTOS
# ==============================
def mostrar_contactos():

    print("====================")
    print("CONTACTOS REGISTRADOS")
    print("====================")

    if len(contactos) == 0:
        print("No se han registrado personas.")
    else:

        for contacto in contactos:

            print("===================================")
            print("Nombre", contacto[0])
            print("Numero de telefono +57", contacto[1])
        
    print()

# ===================
# ELIMINAR CONTACTOS
# ===================
def eliminar_contactos():

    for contacto in contactos:

        print("===================================")
        print("Nombre", contacto[0])
        print("Numero de telefono +57", contacto[1])

    print("==============================================================")
    nombre = input("Ingrese el nombre completo de la persona que deseas eliminar: ")
    print("==============================================================")

    for contacto in contactos:
        if contacto[0] == nombre:
            contactos.remove(contacto)

            print("Contacto eliminado")
    else:
        print("El contacto no existe")

# ===============
# MENU PRINCIPAL
# ===============
opcion = 0

while opcion != 5:

    print("================================")
    print(" MENU DE REGISTRO DE CONTACTOS  ")
    print("================================")
    print("")
    print("1. Registrar personas")
    print("2. Buascar iformacion de la persona")
    print("3. Mostrar contactos registrados")
    print("4. Eliminar contactos")
    print("5. Salir")
    print("")
    print("================================")

    opcion = int(input("Seleccione la opcion  deseada: "))

    if opcion == 1:
        nuevos_contactos()

    elif opcion == 2:
        buscar_informacion()

    elif opcion == 3:
        mostrar_contactos()

    elif opcion == 4:
        eliminar_contactos()

    elif opcion == 5:
        print("Saliendo del sistema...")
    else:
        print("Opcion invalida")