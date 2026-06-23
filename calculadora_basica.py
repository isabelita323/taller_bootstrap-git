def sumar (numwero1, numero2):
    resultado = numero1 + numero2
    return resultado

def restar (numero1, numero2):
    resultado = numero1 - numero2
    return resultado

def multiplicar (numero1, numero2):
    resultado = numero1 * numero2
    return resultado

def dividir (numero1, numero2):
    if numero2 != 0:
        resultado = numero1 / numero2
        return resultado

    
numero1 = float(input("Digite el  número 1: "))
numero2 = float(input("Digite el número 2: "))
print(sumar(-4, -2))
print(f" la suma de {numero1} + {numero2} es: {sumar(numero1, numero2)}")
print(f" la resta de {numero1} - {numero2} es: {restar(numero1, numero2)}")
print(f" la multiplicación de {numero1} * {numero2} es: {multiplicar(numero1, numero2)}")
print(f" la división de {numero1} / {numero2} es: {dividir(numero1, numero2)}")
