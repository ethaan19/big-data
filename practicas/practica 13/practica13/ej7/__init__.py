from datos import estudiantes, calificaciones
from validacion import validar_datos
from estadisticas import (
    calcular_suma_total, calcular_promedio, calcular_mediana, calcular_rango,
    calcular_extremos
)
from analisis import (
    contar_aprobados_reprobados, calcular_porcentaje_aprobados,
    resumen_estado, reporte_individual, estudiantes_por_rango
)
from presentacion import (
    mostrar_encabezado, mostrar_separador, mostrar_datos_iniciales,
    mostrar_reporte_completo, mostrar_analisis_estudiantes, mostrar_informacion_paradigma,
    mostrar_estadisticas_finales
)

def main():
    mostrar_encabezado()
    if not validar_datos(estudiantes, calificaciones):
        return

    mostrar_separador()
    mostrar_datos_iniciales(estudiantes, calificaciones)

    mostrar_separador(largo=True)
    print("   ANÁLISIS ESTADÍSTICO")
    mostrar_separador(largo=True)
    suma_total = calcular_suma_total(calificaciones)
    total_estudiantes = len(calificaciones)
    promedio = calcular_promedio(suma_total, total_estudiantes)
    mediana = calcular_mediana(calificaciones)
    rango, nota_maxima, nota_minima = calcular_rango(calificaciones)
    print(f"Suma total de calificaciones: {suma_total}")
    print(f"Promedio general: {promedio:.2f}")
    print(f"Mediana: {mediana}")
    print(f"Rango (max - min): {rango}")

    mostrar_separador(largo=True)
    print("   ANÁLISIS DE ESTUDIANTES")
    mostrar_separador(largo=True)
    aprobados, reprobados = contar_aprobados_reprobados(estudiantes, calificaciones)
    mejor_estudiante, mejor_nota, peor_estudiante, peor_nota = calcular_extremos(estudiantes, calificaciones)
    porcentaje_aprobados = calcular_porcentaje_aprobados(aprobados, total_estudiantes)
    resumen = resumen_estado(aprobados, reprobados, porcentaje_aprobados)
    print(f"\nResumen: {resumen}")

    mostrar_reporte_completo(
        total_estudiantes, suma_total, promedio,
        aprobados, reprobados, porcentaje_aprobados,
        mejor_estudiante, mejor_nota, peor_estudiante, peor_nota,
        nota_maxima, nota_minima
    )

    mostrar_separador(largo=True)
    print("   REPORTE INDIVIDUAL")
    mostrar_separador(largo=True)
    reporte_individual(estudiantes, calificaciones, promedio)

    mostrar_separador(largo=True)
    print("   ANÁLISIS ADICIONAL")
    mostrar_separador(largo=True)
    estudiantes_por_rango(estudiantes, calificaciones)

    mostrar_informacion_paradigma()
    mostrar_separador(largo=True)
    print("   Procesamiento completado exitosamente")
    mostrar_separador(largo=True)
    mostrar_estadisticas_finales()

if __name__ == "__main__":
    main()