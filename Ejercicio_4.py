# ====================
# ANALIZADOR DE TEXTO
# ====================
while True: 
    print("===================================================")
    print("           ANALIZADOR DE TEXTO O PALABRA           ")
    print("===================================================")
    print("")
    print("      Ingrese el texto  que deseas que analise:    ")
    print("")
    texto = input("")
    print("")
    print("====================================================")

# =====================
# CANTIDAD DE PALABRAS
# =====================
    palabras = texto.split()
    cantidad_palabras = len(palabras)

    print("=======================================")
    print("CANTIDAD DE PALABRAS QUE TIENE EL TEXTO")
    print("=======================================")
    print("")
    print("     El texto que ingresaste tiene     ")
    print("                   ", cantidad_palabras )
    print("                PALABRAS               ")
    print("")
    print("=======================================")

# =======================
# CANTIDAD DE CARACTERES
# =======================
    cantidad_caracteres = len(texto)

    print("=========================================")
    print("CANTIDAD DE CARACTERES QUE TIENE EL TEXTO")
    print("=========================================")
    print("")
    print("      El texto que ingresaste tiene      ")
    print("                    ", cantidad_caracteres)
    print("                CARACTERES               ")
    print("")
    print("=========================================")

# ===========================
# NUMERO DE VOCALES PRESENTE
# ===========================
    vocales = 0

    for letra in texto:
        if letra.lower() in "aeiou":
            vocales += 1

    print("======================================")
    print("CANTIDAD DE VOCALES QUE TIENE EL TEXTO")
    print("======================================")
    print("")
    print("      El texto que ingresaste tiene   ")
    print("                   ", vocales)
    print("                 VOCALES              ")
    print("")
    print("======================================")

# ===================
# OTRA OPERACION MAS
# ===================
    texto_mayuscula = texto.upper()

    print("=====================================================")
    print("            TEXTO CONVERTIDO EN MAYUSCULA            ")
    print("=====================================================")
    print("")
    print(" El texto que ingresaste se convirtio en mayuscula  ")
    print("                   ", texto_mayuscula)
    print("")
    print("=====================================================")

# =========
# PREGUNTA 
# =========
    print("====================================")
    pregunta = input("DESEAS INGRESAR OTRO TEXTO (SI/NO): ")
    print("====================================")

    if pregunta == "no":
        break