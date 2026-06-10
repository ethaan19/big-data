def validar_datos(estudiantes, calificaciones):
    print("Validando datos de entrada...")
    if len(estudiantes) == 0:
        print("ERROR: La lista de estudiantes está vacía")
        print("No se pueden procesar datos inválidos")
        return False
    elif len(calificaciones) == 0:
        print("ERROR: La lista de calificaciones está vacía")
        print("No se pueden procesar datos inválidos")
        return False
    elif len(estudiantes) != len(calificaciones):
        print("ERROR: Las listas deben tener la misma longitud")
        print("No se pueden procesar datos inválidos")
        return False
    else:
        for i, nota in enumerate(calificaciones):
            if nota < 0 or nota > 100:
                print(f"ERROR: La calificación {nota} está fuera del rango válido (0-100)")
                print("No se pueden procesar datos inválidos")
                return False
    print("Resultado: Datos válidos")
    return True