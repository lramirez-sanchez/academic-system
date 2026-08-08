# 🎓 Academic System – SQL & PostgreSQL Project

A relational database system designed to simulate an academic environment.  
Built with PostgreSQL and Python, focusing on database design, SQL queries, and data analysis.

---

## 📌 Project Overview

This project models a real academic system including:

- Students
- Teachers
- Subjects
- Enrollments (many-to-many relationships)
- Exams
- Grades

It allows advanced SQL analysis such as student ranking, subject difficulty, and performance evaluation.

---

## 🧱 Database Schema

The system follows a fully relational model:

- Students ↔ Subjects (many-to-many via enrollments)
- Teachers → Subjects (one-to-many)
- Subjects → Exams (one-to-many)
- Exams → Grades (one-to-many)

---

## ⚙️ Technologies Used

- PostgreSQL
- Python 3
- psycopg (PostgreSQL driver)
- Faker (data generation)
- SQL (advanced queries)

---

## 🚀 Features

### ✔ Database Design
Normalized relational schema with foreign keys and constraints.

### ✔ Data Seeding
Automatic population of the database using Python + Faker.

### ✔ SQL Analysis
Advanced queries including:

- Student average grades
- Top 5 students ranking
- Subject difficulty analysis
- Teacher performance evaluation
- Failed students tracking

---

## 📊 Example Queries

```sql
-- Top students
SELECT s.name, AVG(g.grade) AS average
FROM students s
JOIN grades g ON s.id = g.student_id
GROUP BY s.name
ORDER BY average DESC
LIMIT 5;