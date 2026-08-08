import os
os.environ["PYTHONUTF8"] = "1"

from faker import Faker
import random
from app.db import get_connection

fake = Faker()

conn = get_connection()
cur = conn.cursor()


# 1. STUDENTS

for _ in range(20):
    cur.execute("""
        INSERT INTO students (name, email, birth_date)
        VALUES (%s, %s, %s)
    """, (
        fake.name(),
        fake.email(),
        fake.date_of_birth(minimum_age=18, maximum_age=30)
    ))


# 2. TEACHERS

departments = ["Math", "Physics", "CS", "History"]

for _ in range(5):
    cur.execute("""
        INSERT INTO teachers (name, department)
        VALUES (%s, %s)
    """, (
        fake.name(),
        random.choice(departments)
    ))


# 3. SUBJECTS

cur.execute("SELECT id FROM teachers")
teacher_ids = [row[0] for row in cur.fetchall()]

subjects_list = ["Algebra", "Databases", "Algorithms", "Physics I", "History"]

for subject in subjects_list:
    cur.execute("""
        INSERT INTO subjects (name, teacher_id)
        VALUES (%s, %s)
    """, (
        subject,
        random.choice(teacher_ids)
    ))


# 4. GET REAL IDS 

cur.execute("SELECT id FROM students")
student_ids = [row[0] for row in cur.fetchall()]

cur.execute("SELECT id FROM subjects")
subject_ids = [row[0] for row in cur.fetchall()]

cur.execute("SELECT id FROM exams")
exam_ids = [row[0] for row in cur.fetchall()]


# 5. ENROLLMENTS 

for student_id in student_ids:
    sample_subjects = random.sample(subject_ids, 3)

    for subject_id in sample_subjects:
        cur.execute("""
            INSERT INTO enrollments (student_id, subject_id)
            VALUES (%s, %s)
        """, (student_id, subject_id))


# 6. EXAMS

for subject_id in subject_ids:
    for i in range(2):
        cur.execute("""
            INSERT INTO exams (subject_id, title, exam_date)
            VALUES (%s, %s, %s)
        """, (
            subject_id,
            f"Exam {i+1}",
            fake.date_this_year()
        ))


# 7. GRADES

cur.execute("SELECT id FROM exams")
exam_ids = [row[0] for row in cur.fetchall()]

for student_id in student_ids:
    for exam_id in exam_ids:
        cur.execute("""
            INSERT INTO grades (student_id, exam_id, grade)
            VALUES (%s, %s, %s)
        """, (
            student_id,
            exam_id,
            round(random.uniform(4, 10), 2)
        ))


# COMMIT + CLOSE

conn.commit()
cur.close()
conn.close()

print("Database seeded successfully 🚀")