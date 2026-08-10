# 🎓 Academic System

A backend system that simulates an academic environment using a relational database, REST API, and SQL-based analytics.

The project was built to practice database design, SQL querying, backend development, API design, data validation, and automated testing.

---

## 📌 Project Overview

Academic System models a university environment where students, teachers, subjects, exams, enrollments, and grades are connected through a relational database.

The system exposes this data through a REST API built with FastAPI and provides several analytical endpoints based on SQL queries.

The main goal of the project is to combine:

- Relational database design
- SQL analysis
- Python backend development
- REST API development
- Data validation
- Automated testing

---

## 🏗️ Architecture

The project follows a simple layered structure:

```text
Client
   │
   ▼
FastAPI
   │
   ├── API endpoints
   ├── Pydantic models
   │
   ▼
SQL queries
   │
   ▼
PostgreSQL
   │
   ├── Students
   ├── Teachers
   ├── Subjects
   ├── Enrollments
   ├── Exams
   └── Grades