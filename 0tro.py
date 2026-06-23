def calcular_porcentaje_ganador(votos1, votos2):
    total_votos = votos1 + votos2
    
    if total_votos == 0:
        return 0
        
    votos_ganador = max(votos1, votos2)
    porcentaje = (votos_ganador / total_votos) * 100
    return porcentaje
try:
    votos_candidato1 = int(input("Ingresa la cantidad de votos del candidato 1: "))
    votos_candidato2 = int(input("Ingresa la cantidad de votos del candidato 2: "))
    resultado = calcular_porcentaje_ganador(votos_candidato1, votos_candidato2)
    
    print(f"El porcentaje de votos del ganador es: {resultado:.2f}%")
except ValueError:
    print("Por favor, ingresa números enteros válidos.")