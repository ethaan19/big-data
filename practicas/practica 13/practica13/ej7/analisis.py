def contar_aprobados_suspensos(estudiantes, calificaciones):
    aprobados = 0
    suspensos = 0
    print("Contando aprobados y suspensos...")
    for i in range(len(calificaciones)):
        if calificaciones[i] >= 80:
            aprobados += 1
            print(f"  {estudiantes[i]} APROBÓ con {calificaciones[i]}")
        else:
            suspensos += 1
            print(f"  {estudiantes[i]} REPROBÓ con {calificaciones[i]}")
    print(f"Estudiantes aprobados: {aprobados}")
    print(f"Estudiantes suspensos: {suspensos}")
    return aprobados, suspensos

def calcular_porcentaje_aprobados(aprobados, total_estudiantes):
    return (aprobados / total_estudiantes) * 100

def resumen_estado(aprobados, suspensos, porcentaje_aprobados):
    if aprobados > suspensos:
        return f"Buen rendimiento general: {porcentaje_aprobados:.1f}% de aprobación"
    elif suspensos > aprobados:
        return f"Rendimiento preocupante: solo {porcentaje_aprobados:.1f}% de aprobación"
    else:
        return f"Rendimiento equilibrado: {porcentaje_aprobados:.1f}% de aprobación"

def reporte_individual(estudiantes, calificaciones, promedio):
    print("Análisis individual por estudiante:")
    for i in range(len(estudiantes)):
        diferencia_promedio = calificaciones[i] - promedio
        estado = "APROBADO" if calificaciones[i] >= 80 else "SUSPENSO"
        if diferencia_promedio > 0:
            comparacion = f"(+{diferencia_promedio:.1f} sobre el promedio)"
        elif diferencia_promedio < 0:
            comparacion = f"({diferencia_promedio:.1f} bajo el promedio)"
        else:
            comparacion = "(igual al promedio)"
        print(f"  {estudiantes[i]}: {calificaciones[i]} - {estado} {comparacion}")

def estudiantes_por_rango(estudiantes, calificaciones):
    # Rango excelente (90-100)
    print("Estudiantes por rangos de calificación:")
    excelentes = []
    print("Excelente (90-100):")
    for i in range(len(estudiantes)):
        if 90 <= calificaciones[i] <= 100:
            excelentes.append((estudiantes[i], calificaciones[i]))
            print(f"  {estudiantes[i]}: {calificaciones[i]}")
    if not excelentes:
        print("  Ninguno")

    # Rango bueno (80-89)
    buenos = []
    print("Bueno (80-89):")
    for i in range(len(estudiantes)):
        if 80 <= calificaciones[i] <= 89:
            buenos.append((estudiantes[i], calificaciones[i]))
            print(f"  {estudiantes[i]}: {calificaciones[i]}")
    if not buenos:
        print("  Ninguno")

    # Rango regular (70-79)
    regulares = []
    print("Regular (70-79):")
    for i in range(len(estudiantes)):
        if 70 <= calificaciones[i] <= 79:
            regulares.append((estudiantes[i], calificaciones[i]))
            print(f"  {estudiantes[i]}: {calificaciones[i]}")
    if not regulares:
        print("  Ninguno")

    # Rango deficiente (0-69)
    deficientes = []
    print("Deficiente (0-69):")
    for i in range(len(estudiantes)):
        if 0 <= calificaciones[i] <= 69:
            deficientes.append((estudiantes[i], calificaciones[i]))
            print(f"  {estudiantes[i]}: {calificaciones[i]}")
    if not deficientes:
        print("  Ninguno")