def mostrar_encabezado():
    print("=" * 60)
    print("   SISTEMA MODULAR DE CALIFICACIONES")
    print("=" * 60)

def mostrar_separador(largo=False):
    if largo:
        print("=" * 60)
    else:
        print("-" * 40)

def mostrar_datos_iniciales(estudiantes, calificaciones):
    print("DATOS INICIALES:")
    for i in range(len(estudiantes)):
        print(f"  {estudiantes[i]}: {calificaciones[i]}")

def mostrar_reporte_completo(
    total_estudiantes, suma_total, promedio,
    aprobados, suspensos, porcentaje_aprobados,
    mejor_estudiante, mejor_nota, peor_estudiante, peor_nota,
    nota_maxima, nota_minima
):
    mostrar_separador(largo=True)
    print("   REPORTE COMPLETO")
    mostrar_separador(largo=True)
    print("=== REPORTE COMPLETO ===")
    print(f"Total estudiantes: {total_estudiantes}")
    print(f"Suma total: {suma_total}")
    print(f"Promedio general: {promedio:.2f}")
    print(f"Aprobados: {aprobados} ({porcentaje_aprobados:.1f}%)")
    print(f"suspensos: {suspensos}")
    print("")
    print("=== EXTREMOS ===")
    print(f"Mejor estudiante: {mejor_estudiante} ({mejor_nota})")
    print(f"Peor estudiante: {peor_estudiante} ({peor_nota})")
    print(f"Nota más alta: {nota_maxima}")
    print(f"Nota más baja: {nota_minima}")

def mostrar_analisis_estudiantes():
    print("   ANÁLISIS DE ESTUDIANTES")
    print("=" * 60)

def mostrar_informacion_paradigma():
    print("=" * 60)
    print("   INFORMACIÓN DEL PARADIGMA")
    print("=" * 60)
    print("Paradigma modular utilizado:")
    print("  ✓ Código organizado en módulos y funciones")
    print("  ✓ Sin variables globales innecesarias")
    print("  ✓ Separación clara de responsabilidades")
    print("  ✓ Lógica procedural encapsulada")
    print("  ✓ Código reutilizable y mantenible")

def mostrar_estadisticas_finales():
    print("\nEstadísticas del procesamiento:")
    print(f"  Archivos/módulos utilizados: 5")
    print(f"  Líneas de código ejecutadas: distribuidas en módulos")
    print(f"  Bucles realizados: múltiples for loops")
    print(f"  Operaciones matemáticas: suma, división, comparaciones")
    print(f"  Paradigma: Modular estructurado")