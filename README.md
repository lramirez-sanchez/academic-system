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
```

The application separates API logic, database access, SQL queries, and data models to keep the codebase organized and maintainable.

---

## 🗄️ Database Design

The database follows a normalized relational structure with foreign keys and relationships between the main entities.

### Main entities

- **Students** — student information
- **Teachers** — teacher information
- **Subjects** — academic subjects
- **Enrollments** — relationship between students and subjects
- **Exams** — exams associated with subjects
- **Grades** — grades obtained by students in exams

### Relationships

```text
Students ────────< Enrollments >──────── Subjects
                                          │
                                          │
                                          ▼
                                        Exams
                                          │
                                          ▼
                                        Grades
```

This structure allows the system to perform queries across multiple related tables while maintaining data integrity through relational constraints.

---

## ⚙️ Technologies

- **Python 3**
- **FastAPI**
- **PostgreSQL**
- **psycopg**
- **Pydantic**
- **Faker**
- **Pytest**
- **SQL**

---

## 🚀 Features

### REST API

The API provides endpoints for accessing the main entities of the system:

```text
GET /students
GET /students/{student_id}

GET /subjects
GET /subjects/{subject_id}

GET /teachers
GET /teachers/{teacher_id}

GET /enrollments

GET /grades
```

---

### 📊 SQL Analytics

The project also exposes analytical endpoints based on SQL queries.

#### Top students

```text
GET /analytics/top-students
```

Returns the five students with the highest average grade.

#### Difficult subjects

```text
GET /analytics/difficult-subjects
```

Ranks subjects according to their average grade, allowing the subjects with the lowest performance to be identified.

#### Failed students

```text
GET /analytics/failed-students
```

Returns students and the number of exams they failed.

#### Subject performance

```text
GET /analytics/subject-performance
```

Provides the number of exams and average grade for each subject.

#### Top student by subject

```text
GET /analytics/top-students-by-subject
```

Identifies the highest-performing student in each subject.

#### Student performance

```text
GET /analytics/student-performance
```

Provides an overview of each student's:

- Average grade
- Total number of exams
- Number of failed exams

---

## 🧠 SQL Concepts

The project uses several SQL concepts beyond basic CRUD operations:

- `JOIN`
- `GROUP BY`
- `ORDER BY`
- Aggregate functions such as `AVG()` and `COUNT()`
- `HAVING`
- Common Table Expressions (`WITH`)
- Window functions
- `ROW_NUMBER()`
- Conditional aggregation
- Foreign key relationships

Example:

```sql
SELECT
    students.name,
    ROUND(AVG(grades.grade), 2) AS average_grade
FROM students
JOIN grades
    ON students.id = grades.student_id
GROUP BY students.id, students.name
ORDER BY average_grade DESC
LIMIT 5;
```

This query calculates the average grade for each student and returns the five highest-performing students.

---

## 🧪 Automated Testing

The project includes automated tests using **Pytest**.

The test suite covers the API endpoints and validates expected responses and behavior.

Current test status:

```text
14 passed
```

Tests can be executed with:

```bash
python -m pytest
```

---

## 🌱 Data Seeding

The project includes a data seeding script using **Faker** to generate realistic academic data.

The seed process populates the database with:

- Students
- Teachers
- Subjects
- Enrollments
- Exams
- Grades

This makes it possible to work with a realistic dataset without manually inserting records.

---

## 📁 Project Structure

```text
academic-system/
│
├── app/
│   ├── __init__.py
│   ├── db.py
│   ├── main.py
│   ├── models.py
│   ├── queries.py
│   └── seed.py
│
├── database/
│   └── schema.sql
│
├── analysis/
│   └── ...
│
├── tests/
│   ├── test_api.py
│   └── test_students.py
│
├── .env
├── .gitignore
├── README.md
└── requirements.txt
```

---

## ▶️ Running the Project

### 1. Clone the repository

```bash
git clone https://github.com/lramirez-sanchez/academic-system.git
cd academic-system
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

Activate it on Windows:

```powershell
.venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure environment variables

Create a `.env` file with your PostgreSQL connection information:

```env
DB_NAME=your_database
DB_USER=your_user
DB_PASSWORD=your_password
DB_HOST=localhost
DB_PORT=5432
```

### 5. Initialize the database

Run the SQL schema located in:

```text
database/schema.sql
```

Then populate the database:

```bash
python -m app.seed
```

### 6. Start the API

```bash
uvicorn app.main:app --reload
```

The API will be available at:

```text
http://127.0.0.1:8000
```

Interactive API documentation is available through FastAPI's Swagger UI:

```text
http://127.0.0.1:8000/docs
```

---

## 🔍 Example API Response

Request:

```text
GET /analytics/top-students
```

Example response:

```json
[
  {
    "name": "Renee Werner",
    "average_grade": 7.92
  },
  {
    "name": "Marc Ferrell",
    "average_grade": 7.78
  },
  {
    "name": "Jeffrey Glass",
    "average_grade": 7.76
  }
]
```

---

## 🎯 Project Goals

This project was developed as a practical exercise in backend and database development.

It focuses on:

- Designing relational databases
- Writing non-trivial SQL queries
- Building REST APIs with Python
- Separating application responsibilities
- Validating API responses with Pydantic
- Generating realistic test data
- Writing automated tests
- Structuring a maintainable backend project

---

## 👩‍💻 Author

**Lucía Ramírez**

Computer Engineering student interested in:

- Backend development
- Databases
- Automation
- Software development
- Data and APIs