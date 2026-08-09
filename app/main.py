from fastapi import FastAPI
from app.db import get_connection
from app.models import Student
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

    cur.close()
    conn.close()
    return student