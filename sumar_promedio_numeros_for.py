numero = 0
contadorNegativos = 0
contadorPositivos = 0
contadorCeros = 0
sumaNumeros = 0

for i in range(1, 11):
    numero = int(input(f"Digite el número {i}: "))
    if numero < 0:
        contadorNegativos += 1
    elif numero > 0:
        contadorPositivos += 1
    else:
        contadorCeros += 1
    sumaNumeros += numero

promedioNumeros = sumaNumeros / 10

print(f"cantidad ceros: {contadorCeros}")
print(f"cantidad Negativos: {contadorNegativos}")
print(f"cantidad positivos: {contadorPositivos}")
print(f"suma de Numeros: {sumaNumeros}")
print(f"promedio Numeros: {promedioNumeros}")

