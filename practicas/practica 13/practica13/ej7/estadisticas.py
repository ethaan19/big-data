def calcular_suma_total(calificaciones):
    suma_total = 0
    print("Calculando suma total...")
    for nota in calificaciones:
        suma_total += nota
        print(f"  Sumando {nota}: total parcial = {suma_total}")
    return suma_total

def calcular_promedio(suma_total, total_estudiantes):
    return suma_total / total_estudiantes

def calcular_mediana(calificaciones):
    print("Calculando mediana...")
    calificaciones_ordenadas = calificaciones.copy()
    # Ordenamiento burbuja manual
    n = len(calificaciones_ordenadas)
    for i in range(n):
        for j in range(0, n-1-i):
            if calificaciones_ordenadas[j] > calificaciones_ordenadas[j+1]:
                calificaciones_ordenadas[j], calificaciones_ordenadas[j+1] = calificaciones_ordenadas[j+1], calificaciones_ordenadas[j]
    print(f"Calificaciones ordenadas: {calificaciones_ordenadas}")
    if n % 2 == 0:
        mediana = (calificaciones_ordenadas[n//2 - 1] + calificaciones_ordenadas[n//2]) / 2
    else:
        mediana = calificaciones_ordenadas[n//2]
    return mediana

def calcular_rango(calificaciones):
    nota_maxima = calificaciones[0]
    nota_minima = calificaciones[0]
    for nota in calificaciones[1:]:
        if nota > nota_maxima:
            nota_maxima = nota
        if nota < nota_minima:
            nota_minima = nota
    rango = nota_maxima - nota_minima
    return rango, nota_maxima, nota_minima

def calcular_extremos(estudiantes, calificaciones):
    mejor_nota = calificaciones[0]
    peor_nota = calificaciones[0]
    mejor_estudiante = estudiantes[0]
    peor_estudiante = estudiantes[0]
    for i in range(1, len(calificaciones)):
        if calificaciones[i] > mejor_nota:
            mejor_nota = calificaciones[i]
            mejor_estudiante = estudiantes[i]
            print(f"  Nuevo mejor: {mejor_estudiante} ({mejor_nota})")
        if calificaciones[i] < peor_nota:
            peor_nota = calificaciones[i]
            peor_estudiante = estudiantes[i]
            print(f"  Nuevo peor: {peor_estudiante} ({peor_nota})")
    return mejor_estudiante, mejor_nota, peor_estudiante, peor_nota