def calcular_promedio(a, b):
    return (a + b) / 2
resultado = calcular_promedio(10, 20)
print(f"El promedio de 10 y 20 es: {resultado}")

def convertir_pesos_a_dolares(pesos, tasa_cambio=4000):
    return pesos / tasa_cambio 
dolares = convertir_pesos_a_dolares(4000)
print(f"4000 pesos equivalen a {dolares} dólares")

def sumar_hasta_72(n):
    total = 0
    for i in range(1, n + 1):
        total += i
    return total
n = 72
resultado = sumar_hasta_72(n)
print(f"La suma de los números del 1 al {n} es: {resultado}")
