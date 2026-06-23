suma = 0 
numero = -1

print("Ingrese números para sumar. Ingrese 0 para finalizar.")
while numero != 0:
    numero = int(input("Ingrese un número: "))
    suma += numero
print(f"La suma de los números ingresados es: {suma}")


pasaword = input("Ingrese su contraseña: ")
while pasaword != "secreto123":
    print("Contraseña incorrecta. Intente nuevamente.")
    pasaword = input("Ingrese su contraseña: ")
    print("Contraseña correcta. Bienvenido.")