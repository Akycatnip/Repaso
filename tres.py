from dos import hola, pedir_hasta_cero

def menu():
    while True:
        print("=== MENÚ ===")
        print("1. Saludar")
        print("2. Número")
        print("3. Salir")

        opcion = input("Elige una opción: ")

        if opcion == "1":
            hola()

        elif opcion == "2":
            pedir_hasta_cero()

        elif opcion == "3":
            print("Adiós!")
            break

        else:
            print("Opción no válida.")

menu()
