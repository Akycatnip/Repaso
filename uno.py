# Condicionales
#
# Crea los siguientes programas en python
# 1. "par_impar.py"Lee desde el teclado un número entero y determina si es par o impar.
num = int(input("Dame un número\n"))
if num%2==0:
    print(f"{num} es Par")
elif num ==0:
    print("Es 0")
else:
    print(f"{num} es Impar")

