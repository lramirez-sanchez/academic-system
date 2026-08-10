from fastapi.testclient import TestClient

from app.main import app


client = TestClient(app)


def test_get_students():
    response = client.get("/students")

    assert response.status_code == 200
    assert isinstance(response.json(), list)
    assert len(response.json()) > 0


def test_get_student():
    response = client.get("/students/1")

    assert response.status_code == 200

    student = response.json()

    assert "id" in student
    assert "name" in student
    assert "email" in student
    assert "birth_date" in student


def test_get_student_not_found():
    response = client.get("/students/999")

    assert response.status_code == 404


def test_get_subjects():
    response = client.get("/subjects")

    assert response.status_code == 200
    assert isinstance(response.json(), list)
    assert len(response.json()) > 0


def test_get_teachers():
    response = client.get("/teachers")

    assert response.status_code == 200
    assert isinstance(response.json(), list)
    assert len(response.json()) > 0


def test_get_enrollments():
    response = client.get("/enrollments")

    assert response.status_code == 200
    assert isinstance(response.json(), list)
    assert len(response.json()) > 0


def test_get_grades():
    response = client.get("/grades")

    assert response.status_code == 200
    assert isinstance(response.json(), list)
    assert len(response.json()) > 0


def test_top_students():
    response = client.get("/analytics/top-students")

    assert response.status_code == 200

    students = response.json()

    assert len(students) == 5
    assert "name" in students[0]
    assert "average_grade" in students[0]


def test_difficult_subjects():
    response = client.get("/analytics/difficult-subjects")

    assert response.status_code == 200

    subjects = response.json()

    assert len(subjects) > 0
    assert "name" in subjects[0]
    assert "average_grade" in subjects[0]


def test_failed_students():
    response = client.get("/analytics/failed-students")

    assert response.status_code == 200

    students = response.json()

    assert len(students) > 0
    assert "name" in students[0]
    assert "failed_exams" in students[0]


def test_subject_performance():
    response = client.get("/analytics/subject-performance")

    assert response.status_code == 200

    subjects = response.json()

    assert len(subjects) > 0
    assert "name" in subjects[0]
    assert "exam_count" in subjects[0]
    assert "average_grade" in subjects[0]


def test_top_students_by_subject():
    response = client.get("/analytics/top-students-by-subject")

    assert response.status_code == 200

    students = response.json()

    assert len(students) > 0
    assert "subject" in students[0]
    assert "student" in students[0]
    assert "average_grade" in students[0]


def test_student_performance():
    response = client.get("/analytics/student-performance")

    assert response.status_code == 200

    students = response.json()

    assert len(students) > 0
    assert "name" in students[0]
    assert "average_grade" in students[0]
    assert "total_exams" in students[0]
    assert "failed_exams" in students[0]