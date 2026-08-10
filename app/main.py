from fastapi import FastAPI, HTTPException
import psycopg

from app.db import get_connection, get_cursor
from app.models import (
    Student,
    Subject,
    Teacher,
    Enrollment,
    Grade,
    StudentAverage,
    SubjectDifficulty,
    FailedStudent,
    SubjectPerformance,
    TopStudentBySubject,
    StudentPerformance,
)
from app.queries import (
    GET_STUDENTS,
    GET_STUDENT,
    GET_SUBJECTS,
    GET_SUBJECT,
    GET_TEACHERS,
    GET_TEACHER,
    GET_ENROLLMENTS,
    GET_GRADES,
    GET_TOP_STUDENTS,
    GET_DIFFICULT_SUBJECTS,
    GET_FAILED_STUDENTS,
    GET_SUBJECT_PERFORMANCE,
    GET_TOP_STUDENTS_BY_SUBJECT,
    GET_STUDENT_PERFORMANCE,
)


app = FastAPI()


@app.get("/")
def root():
    return {"message": "Academic System API"}


@app.get("/students", response_model=list[Student])
def get_students():
    conn = get_connection()
    cur = get_cursor(conn)

    cur.execute(GET_STUDENTS)
    students = cur.fetchall()

    cur.close()
    conn.close()

    return students


@app.get("/students/{student_id}", response_model=Student)
def get_student(student_id: int):
    conn = get_connection()
    cur = get_cursor(conn)

    cur.execute(GET_STUDENT, (student_id,))
    student = cur.fetchone()

    cur.close()
    conn.close()

    if student is None:
        raise HTTPException(
            status_code=404,
            detail="Student not found"
        )

    return student


@app.get("/subjects", response_model=list[Subject])
def get_subjects():
    conn = get_connection()
    cur = get_cursor(conn)

    cur.execute(GET_SUBJECTS)
    subjects = cur.fetchall()

    cur.close()
    conn.close()

    return subjects


@app.get("/subjects/{subject_id}", response_model=Subject)
def get_subject(subject_id: int):
    conn = get_connection()
    cur = get_cursor(conn)

    cur.execute(GET_SUBJECT, (subject_id,))
    subject = cur.fetchone()

    cur.close()
    conn.close()

    if subject is None:
        raise HTTPException(
            status_code=404,
            detail="Subject not found"
        )

    return subject


@app.get("/teachers", response_model=list[Teacher])
def get_teachers():
    conn = get_connection()
    cur = get_cursor(conn)

    cur.execute(GET_TEACHERS)
    teachers = cur.fetchall()

    cur.close()
    conn.close()

    return teachers


@app.get("/teachers/{teacher_id}", response_model=Teacher)
def get_teacher(teacher_id: int):
    conn = get_connection()
    cur = get_cursor(conn)

    cur.execute(GET_TEACHER, (teacher_id,))
    teacher = cur.fetchone()

    cur.close()
    conn.close()

    if teacher is None:
        raise HTTPException(
            status_code=404,
            detail="Teacher not found"
        )

    return teacher


@app.get("/enrollments", response_model=list[Enrollment])
def get_enrollments():
    conn = get_connection()
    cur = get_cursor(conn)

    cur.execute(GET_ENROLLMENTS)
    enrollments = cur.fetchall()

    cur.close()
    conn.close()

    return enrollments


@app.get("/grades", response_model=list[Grade])
def get_grades():
    conn = get_connection()
    cur = get_cursor(conn)

    cur.execute(GET_GRADES)
    grades = cur.fetchall()

    cur.close()
    conn.close()

    return grades


@app.get(
    "/analytics/top-students",
    response_model=list[StudentAverage]
)
def get_top_students():
    conn = get_connection()
    cur = get_cursor(conn)

    cur.execute(GET_TOP_STUDENTS)
    students = cur.fetchall()

    cur.close()
    conn.close()

    return students


@app.get(
    "/analytics/difficult-subjects",
    response_model=list[SubjectDifficulty]
)
def get_difficult_subjects():
    conn = get_connection()
    cur = get_cursor(conn)

    cur.execute(GET_DIFFICULT_SUBJECTS)
    subjects = cur.fetchall()

    cur.close()
    conn.close()

    return subjects


@app.get(
    "/analytics/failed-students",
    response_model=list[FailedStudent]
)
def get_failed_students():
    conn = get_connection()
    cur = get_cursor(conn)

    cur.execute(GET_FAILED_STUDENTS)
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
    cur = get_cursor(conn)

    cur.execute(GET_SUBJECT_PERFORMANCE)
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
    cur = get_cursor(conn)

    cur.execute(GET_TOP_STUDENTS_BY_SUBJECT)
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
    cur = get_cursor(conn)

    cur.execute(GET_STUDENT_PERFORMANCE)
    students = cur.fetchall()

    cur.close()
    conn.close()

    return students