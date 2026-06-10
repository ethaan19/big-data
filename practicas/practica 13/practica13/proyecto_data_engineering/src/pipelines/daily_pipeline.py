from ingestion.file_readers import read_students, read_grades
from transformation.validation import validate_students_and_grades
from transformation.cleaning import clean_names
from models.schemas import create_student_records
from utils.logging import log_info, log_error

def stats(records):
    grades = [r.grade for r in records]
    total = sum(grades)
    avg = total / len(grades)
    grades_sorted = sorted(grades)
    n = len(grades)
    median = (grades_sorted[n//2] if n % 2 else (grades_sorted[n//2-1] + grades_sorted[n//2]) / 2)
    max_grade = max(grades)
    min_grade = min(grades)
    return {
        "total": total,
        "average": avg,
        "median": median,
        "max": max_grade,
        "min": min_grade,
        "range": max_grade - min_grade
    }

def run():
    log_info("Inicio pipeline diario")
    students = read_students("data/raw/students.csv")
    grades = read_grades("data/raw/grades.csv")
    valid, msg = validate_students_and_grades(students, grades)
    if not valid:
        log_error(msg)
        return
    students = clean_names(students)
    records = create_student_records(students, grades)
    result_stats = stats(records)
    log_info(f"Estadísticas: {result_stats}")
    # Aquí puedes agregar reportes o guardado de resultados

if __name__ == "__main__":
    run()