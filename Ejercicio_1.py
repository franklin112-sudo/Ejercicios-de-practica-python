
#  Registro Académico de Estudiantes 

resumen = []

# ==========================================
#     RREGISTRO PRINCIPAL DE ESTUDIANTES
# ==========================================

while True:

    print("====================================")
    print("       REGISTRO DE ESTUDIANTE       ")
    print("====================================")
    print("")

    nombre = input("Ingrese su nombre: ")

    print("")
    print("----INGRESE SUS NOTAS ACADEMICAS----")
    print("")

    nota1 = float(input("Nota 1: "))
    nota2 = float(input("Nota 2: "))
    nota3 = float(input("Nota 2: "))

    print("")
    print("====================================")
    print(" RESULTADO DE SUS NOTAS ACADEMICAS ")
    print("====================================")
    print("")

    promedio = (nota1 + nota2 + nota3) / 3

    print("PROMEDIO", promedio)

    if promedio >= 3.0:
        estado = "APRUEBAS"
        print("APRUEBAS")
    else:
        estado = "REPRUEBAS"
        print("REPRUEBAS")

    print("")
    print("====================================")
    print("")
    pregunta = input("¿Quieres registrar otro estudiante (si/no)?: ")

        # Guardar datos del dia
    resumen_ = (nombre, nota1, nota2, nota3, promedio, estado)

    # Agregar al resumen del dia
    resumen.append(resumen_)

    if pregunta == "no":
        break

# =======================================
#   RESUMEN DEL REGISTRO DE ESTUDIANTES
# =======================================

for resumen_ in resumen:

    print("================================")
    print("        RESUMEN DEL DIA        ")
    print("================================")
    print("---------------------------")
    print("Nombre:", resumen_[0])
    print("Calificaciones")
    print("Nota 1:", resumen_[1])
    print("Nota 2:", resumen_[2])
    print("Nota 3:", resumen_[3])
    print("Promedio de las notas:", resumen_[4])
    print("Estado", resumen_[5])