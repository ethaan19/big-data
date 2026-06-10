def validate_students_and_grades(students, grades):
    if not students:
        return False, "La lista de estudiantes está vacía"
    if not grades:
        return False, "La lista de calificaciones está vacía"
    if len(students) != len(grades):
        return False, "Las listas deben tener la misma longitud"
    for grade in grades:
        if grade < 0 or grade > 100:
            return False, f"La calificación {grade} está fuera del rango válido (0-100)"
    return True, ""