
# Cajero automatico

saldo = 1000000

# ====================================
#     CONSULTAR SALDO DE LA CUENTA
# ====================================

def Consultar_Saldo():

    print("===============================")
    print("   SALDO ACTUAL DE LA CUENTA   ")
    print("===============================")
    print("")

    print(saldo)

    print("")
    print("================================")

# ====================================
#          FORMA DE RETIRO
# ====================================

def Forma_Retiro():
    global saldo

    print("==============================")
    print("     CUANTO VAS A RETIRAR     ")
    print("==============================")
    print("")
    retiro = float(input("Cuanto deseas retirar: "))
    print("")
    print("==============================")

    if retiro <= 0:
        print("=============================")
        print("          NO VALIDO          ")
        print("=============================")

    else:
        if retiro <= saldo:
            saldo = saldo - retiro

            print("=========================")
            print("       RETIRO EXITO      ")
            print("=========================")
            print("       Saldo Actual      ")
            print(           saldo           )
            print("=========================")

        else:
            print("========================")
            print("   SALDO INSUFICIENTE   ")
            print("========================")

# ====================================
#          FORMA DE DEPOSITO
# ====================================

def Forma_Deposito():
    global saldo

    print("==============================")
    print("    CUANTO VAS A DEPOSITAR    ")
    print("==============================")
    print("")
    deposito = float(input(""))
    print("")
    print("==============================")

    if deposito <= 0:

        print("============================")
        print("      DEPOSITO DENEGADO     ")
        print("============================")

    else:

        saldo = saldo + deposito

        print("===========================")
        print("      DEPOSITO EXITOSO     ")
        print("===========================")
        print("        Saldo Actual       ")
        print(            saldo            )
        print("===========================")

# ===================================
#          MENU DEL SISTEMA
# ===================================

opcion = 0

while opcion != 4:

    print("=========================")
    print("   CAJERO AUTOMATICO     ")
    print("=========================")
    print("1. Consultar Saldo")
    print("2. Retirar Dinero")
    print("3. Depositar Dinero")
    print("4. Salir del Cajero")
    print("=========================")

    opcion = int(input("Seleccione una opcion: "))

    if opcion == 1:
        Consultar_Saldo()

    elif opcion == 2:
        Forma_Retiro()

    elif opcion == 3:
        Forma_Deposito()

    elif opcion == 4:
        print("Saliendo del sistema....")
    else:
        print("Opcion invalida")

