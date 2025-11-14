def pedir_hasta_cero():
    while True:
        try:
            numero = int(input("Introduce un número:\n"))
            if numero == 0:
                print("¡Correcto! Fin del programa.")
                return
            print("Inténtalo otra vez")
        except ValueError:
            print("Entrada no válida. Introduce un número entero.")



def hola():
    nombre = input("Tu nombre?\n")
    if nombre == "Marta":
        print("Tenemos el mismo nombre!")
        return
    else:
        print(f"Hola {nombre}!")
        return


