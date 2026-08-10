from fastapi import FastAPI, HTTPException
from app.db import get_connection
from app.models import Student, Subject, Teacher, Enrollment, Grade, StudentAverage, SubjectDifficulty, FailedStudent, SubjectPerformance, TopStudentBySubject, StudentPerformance
import psycopg

app = FastAPI()


@app.get("/")
def root():
    return {"message": "Academic System API"}


@app.get("/students", response_model=list[Student])
def get_students():
    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
        SELECT id, name, email, birth_date
        FROM students
        ORDER BY id
    """)

    rows = cur.fetchall()

    students = [
        {
            "id": row[0],
            "name": row[1],
            "email": row[2],
            "birth_date": row[3]
        }
        for row in rows
    ]

    cur.close()
    conn.close()

    return students

@app.get("/students/{student_id}", response_model=Student)
def get_student(student_id: int):
    conn = get_connection()
    cur = conn.cursor(row_factory=psycopg.rows.dict_row)

    cur.execute("""
        SELECT id, name, email, birth_date
        FROM students
        WHERE id = %s
    """, (student_id,))

    student = cur.fetchone()

    if student is None:
        raise HTTPException(status_code=404, detail="Student not found")

    cur.close()
    conn.close()
    return student

@app.get("/subjects", response_model=list[Subject])
def get_subjects():
    conn = get_connection()
    cur = conn.cursor(row_factory=psycopg.rows.dict_row)

    cur.execute("""
        SELECT id, name, teacher_id
        FROM subjects
        ORDER BY id
    """)

    subjects = cur.fetchall()

    cur.close()
    conn.close()

    return subjects

@app.get("/subjects/{subject_id}", response_model=Subject)
def get_subject(subject_id: int):
    conn = get_connection()
    cur = conn.cursor(row_factory=psycopg.rows.dict_row)

    cur.execute("""
        SELECT id, name, teacher_id
        FROM subjects
        WHERE id = %s
    """, (subject_id,))

    subject = cur.fetchone()

    if subject is None:
        raise HTTPException(
            status_code=404,
            detail="Subject not found"
        )

    cur.close()
    conn.close()

    return subject


@app.get("/teachers", response_model=list[Teacher])
def get_teachers():
    conn = get_connection()
    cur = conn.cursor(row_factory=psycopg.rows.dict_row)

    cur.execute("""
        SELECT id, name, department
        FROM teachers
        ORDER BY id
    """)

    teachers = cur.fetchall()

    cur.close()
    conn.close()

    return teachers

@app.get("/teachers/{teacher_id}", response_model=Teacher)
def get_teacher(teacher_id: int):
    conn = get_connection()
    cur = conn.cursor(row_factory=psycopg.rows.dict_row)

    cur.execute("""
        SELECT id, name, department
        FROM teachers
        WHERE id = %s
    """, (teacher_id,))

    teacher = cur.fetchone()

    if teacher is None:
        raise HTTPException(
            status_code=404,
            detail="Teacher not found"
        )

    cur.close()
    conn.close()

    return teacher

@app.get("/enrollments", response_model=list[Enrollment])
def get_enrollments():
    conn = get_connection()
    cur = conn.cursor(row_factory=psycopg.rows.dict_row)

    cur.execute("""
        SELECT student_id, subject_id
        FROM enrollments
        ORDER BY student_id, subject_id
    """)

    enrollments = cur.fetchall()

    cur.close()
    conn.close()

    return enrollments

@app.get("/grades", response_model=list[Grade])
def get_grades():
    conn = get_connection()
    cur = conn.cursor(row_factory=psycopg.rows.dict_row)

    cur.execute("""
        SELECT student_id, exam_id, grade
        FROM grades
        ORDER BY student_id, exam_id
    """)

    grades = cur.fetchall()

    cur.close()
    conn.close()

    return grades

@app.get("/analytics/top-students", response_model=list[StudentAverage])
def get_top_students():
    conn = get_connection()
    cur = conn.cursor(row_factory=psycopg.rows.dict_row)

    cur.execute("""
        SELECT
            students.name,
            ROUND(AVG(grades.grade), 2) AS average_grade
        FROM students
        JOIN grades ON students.id = grades.student_id
        GROUP BY students.id, students.name
        ORDER BY average_grade DESC
        LIMIT 5
    """)

    students = cur.fetchall()

    cur.close()
    conn.close()

    return students

@app.get("/analytics/difficult-subjects", response_model=list[SubjectDifficulty])
def get_difficult_subjects():
    conn = get_connection()
    cur = conn.cursor(row_factory=psycopg.rows.dict_row)

    cur.execute("""
        SELECT
            subjects.name,
            ROUND(AVG(grades.grade), 2) AS average_grade
        FROM subjects
        JOIN exams ON subjects.id = exams.subject_id
        JOIN grades ON exams.id = grades.exam_id
        GROUP BY subjects.id, subjects.name
        ORDER BY average_grade ASC
    """)

    subjects = cur.fetchall()

    cur.close()
    conn.close()

    return subjects

@app.get("/analytics/failed-students", response_model=list[FailedStudent])
def get_failed_students():
    conn = get_connection()
    cur = conn.cursor(row_factory=psycopg.rows.dict_row)

    cur.execute("""
        SELECT
            students.name,
            COUNT(grades.id) AS failed_exams
        FROM students
        JOIN grades ON students.id = grades.student_id
        WHERE grades.grade < 5
        GROUP BY students.id, students.name
        HAVING COUNT(grades.id) > 0
        ORDER BY failed_exams DESC
    """)

    students = cur.fetchall()

    cur.close()
    conn.close()

    return students


@app.get(
    "/analytics/subject-performance",
    response_model=list[SubjectPerformance]
)
def get_subject_performance():
    conn = get_connection()
    cur = conn.cursor(row_factory=psycopg.rows.dict_row)

    cur.execute("""
        SELECT
            subjects.name,
            COUNT(grades.id) AS exam_count,
            ROUND(AVG(grades.grade), 2) AS average_grade
        FROM subjects
        JOIN exams ON subjects.id = exams.subject_id
        JOIN grades ON exams.id = grades.exam_id
        GROUP BY subjects.id, subjects.name
        ORDER BY average_grade DESC
    """)

    subjects = cur.fetchall()

    cur.close()
    conn.close()

    return subjects


@app.get(
    "/analytics/top-students-by-subject",
    response_model=list[TopStudentBySubject]
)
def get_top_students_by_subject():
    conn = get_connection()
    cur = conn.cursor(row_factory=psycopg.rows.dict_row)

    cur.execute("""
        WITH student_subject_averages AS (
            SELECT
                subjects.id AS subject_id,
                subjects.name AS subject,
                students.id AS student_id,
                students.name AS student,
                AVG(grades.grade) AS average_grade
            FROM students
            JOIN grades
                ON students.id = grades.student_id
            JOIN exams
                ON grades.exam_id = exams.id
            JOIN subjects
                ON exams.subject_id = subjects.id
            GROUP BY
                subjects.id,
                subjects.name,
                students.id,
                students.name
        ),
        ranked_students AS (
            SELECT
                subject,
                student,
                average_grade,
                ROW_NUMBER() OVER (
                    PARTITION BY subject
                    ORDER BY average_grade DESC
                ) AS position
            FROM student_subject_averages
        )
        SELECT
            subject,
            student,
            ROUND(average_grade, 2) AS average_grade
        FROM ranked_students
        WHERE position = 1
        ORDER BY subject;
    """)

    students = cur.fetchall()

    cur.close()
    conn.close()

    return students

@app.get(
    "/analytics/student-performance",
    response_model=list[StudentPerformance]
)
def get_student_performance():
    conn = get_connection()
    cur = conn.cursor(row_factory=psycopg.rows.dict_row)

    cur.execute("""
        SELECT
            students.name,
            ROUND(AVG(grades.grade), 2) AS average_grade,
            COUNT(grades.id) AS total_exams,
            COUNT(*) FILTER (WHERE grades.grade < 5) AS failed_exams
        FROM students
        JOIN grades
            ON students.id = grades.student_id
        GROUP BY students.id, students.name
        ORDER BY average_grade DESC;
    """)

    students = cur.fetchall()

    cur.close()
    conn.close()

    return students