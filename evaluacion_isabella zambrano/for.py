"""realizar un algoritno que lea (n) nuemeros y luego calcula y imprima cantidad de impares  promedio de positivos 
y promedio de negativos
"""
cantidad = int(input("Ingrese la cantidad de numeros a ingresar positivos y negativos:"))

cantidad_positivos = 0
cantidad_negativos = 0
suma_positivos = 0
suma_negativos = 0
promedio_positivos = 0
promedio_negativos = 0
contador_ceros = 0
numero_mayor= 0

if cantidad > 0:
    cantidad= cantidad +1
    for i in range(1, cantidad): numero = int(input(f"Ingrese el número {i}: "))
if numero > 0:
 cantidad_positivos += 1
suma_positivos += numero 
suma_positivos = suma_positivos + numero
if numero > numero_mayor:
                numero_mayor = numero
elif numero < 0:
    cantidad_negativos += 1
    suma_negativos += numero
else:
    cantidad_negativos=cantidad_negativos
    cantidad_positivos=cantidad_positivos
    suma_positivos=suma_positivos
    suma_negativos=suma_negativos
    contador_ceros= contador_ceros+1
print(f"Cantidad de números positivos: {cantidad_positivos}")
print(f"Suma de números positivos: {suma_positivos}")
print(f"Cantidad de números negativos: {cantidad_negativos}")
print(f"Suma de números negativos: {suma_negativos}")
print("Ingresaste estos numeros 0: " , contador_ceros)
print("El numero mayor es: ", numero_mayor)
if cantidad_positivos > 0 :
     promedio_positivos = suma_positivos / cantidad_positivos
     print(f"Promedio de números positivos: {promedio_positivos}")
else:
        print("No se pueden calcular el promedio de los numeros positivos porque no ingresaste numeros positivos.")
if cantidad_negativos > 0:
    promedio_negativos = suma_negativos / cantidad_negativos
    print(f"Promedio de números negativos: {promedio_negativos}")
else:
    print("No se pueden calcular el promedio de los numeros negativos porque no ingresaste numeros negativos.")

     
        
                     

