from datetime import date
from pydantic import BaseModel


class Student(BaseModel):
    id: int
    name: str
    email: str
    birth_date: date

class Subject(BaseModel):
    id: int
    name: str
    teacher_id: int

class Teacher(BaseModel):
    id: int
    name: str
    department: str

class Enrollment(BaseModel):
    student_id: int
    subject_id: int

class Grade(BaseModel):
    student_id: int
    exam_id: int
    grade: float

class StudentAverage(BaseModel):
    name: str
    average_grade: float

class SubjectDifficulty(BaseModel):
    name: str
    average_grade: float

class FailedStudent(BaseModel):
    name: str
    failed_exams: int

class SubjectPerformance(BaseModel):
    name: str
    exam_count: int
    average_grade: float

class TopStudentBySubject(BaseModel):
    subject: str
    student: str
    average_grade: float

class StudentPerformance(BaseModel):
    name: str
    average_grade: float
    total_exams: int
    failed_exams: int