
suma_positivas = 0
cont_positivas = 0
suma_negativas = 0
cont_negativas = 0
cont_cero = 0
cont_30_50 = 0
cont_menos3_menos11 = 0
suma_total = 0


for i in range(10):
    temp = float(input(f"Ingresa la temperatura {i+1}: "))
    
    
    suma_total += temp
    
    
    if temp > 0:
        suma_positivas += temp
        cont_positivas += 1
        if 30 <= temp <= 50:
            cont_30_50 += 1
    elif temp < 0:
        suma_negativas += temp
        cont_negativas += 1
        if -11 <= temp <= -3:
            cont_menos3_menos11 += 1
    else:
        cont_cero += 1


promedio_total = suma_total / 10
promedio_positivas = suma_positivas / cont_positivas if cont_positivas > 0 else 0
promedio_negativas = suma_negativas / cont_negativas if cont_negativas > 0 else 0


print(f"Promedio de todas las temperaturas: {promedio_total}")
print(f"Promedio de positivas: {promedio_positivas}")
print(f"Promedio de negativas: {promedio_negativas}")
print(f"Cantidad en cero: {cont_cero}")
print(f"Cantidad entre 30 y 50: {cont_30_50}")
print(f"Cantidad entre -3 y -11: {cont_menos3_menos11}")