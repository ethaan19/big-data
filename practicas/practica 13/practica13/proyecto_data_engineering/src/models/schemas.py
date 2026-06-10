from typing import List

class StudentRecord:
    def __init__(self, name: str, grade: int):
        self.name = name
        self.grade = grade

def create_student_records(names: List[str], grades: List[int]) -> List[StudentRecord]:
    return [StudentRecord(n, g) for n, g in zip(names, grades)]