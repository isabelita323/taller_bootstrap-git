"""
REALICE UN ALGORITMO QUE SOLICITE UN USUARIO Y UN PASSWORD MIENTRAS EL USUARIO
SEA DIFERENTE A 'SENA' Y PASSWOR DIFERENTE A '2026'
CONTAR E IMPRIMIR CUANTAS CUANTAS VECES SE REPITIO EL CICLO
"""
usuario = "sena"
contrasena = "2026"
contador = 1
usuario = input("Digita el usuario: ")
contrasena = input("Digita la contraseña: ")

while usuario != "sena" or contrasena != "2026":
    print("usuario o contraseña incorrecta")
    contador = contador+1
    usuario = input("Digita el usuario: ")
    contrasena = input("Digita la contraseña: ")

print(f"Bienvenido\n"f"Intentos de ingresos: {contador}")




