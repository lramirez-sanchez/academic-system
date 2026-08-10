GET_STUDENTS = """
    SELECT id, name, email, birth_date
    FROM students
    ORDER BY id
"""

GET_STUDENT = """
    SELECT id, name, email, birth_date
    FROM students
    WHERE id = %s
"""

GET_SUBJECTS = """
    SELECT id, name, teacher_id
    FROM subjects
    ORDER BY id
"""

GET_SUBJECT = """
    SELECT id, name, teacher_id
    FROM subjects
    WHERE id = %s
"""

GET_TEACHERS = """
    SELECT id, name, department
    FROM teachers
    ORDER BY id
"""

GET_TEACHER = """
    SELECT id, name, department
    FROM teachers
    WHERE id = %s
"""

GET_ENROLLMENTS = """
    SELECT student_id, subject_id
    FROM enrollments
    ORDER BY student_id, subject_id
"""

GET_GRADES = """
    SELECT student_id, exam_id, grade
    FROM grades
    ORDER BY student_id, exam_id
"""

GET_TOP_STUDENTS = """
    SELECT
        students.name,
        ROUND(AVG(grades.grade), 2) AS average_grade
    FROM students
    JOIN grades ON students.id = grades.student_id
    GROUP BY students.id, students.name
    ORDER BY average_grade DESC
    LIMIT 5
"""

GET_DIFFICULT_SUBJECTS = """
    SELECT
        subjects.name,
        ROUND(AVG(grades.grade), 2) AS average_grade
    FROM subjects
    JOIN exams ON subjects.id = exams.subject_id
    JOIN grades ON exams.id = grades.exam_id
    GROUP BY subjects.id, subjects.name
    ORDER BY average_grade ASC
"""

GET_FAILED_STUDENTS = """
    SELECT
        students.name,
        COUNT(grades.id) AS failed_exams
    FROM students
    JOIN grades ON students.id = grades.student_id
    WHERE grades.grade < 5
    GROUP BY students.id, students.name
    HAVING COUNT(grades.id) > 0
    ORDER BY failed_exams DESC
"""

GET_SUBJECT_PERFORMANCE = """
    SELECT
        subjects.name,
        COUNT(grades.id) AS exam_count,
        ROUND(AVG(grades.grade), 2) AS average_grade
    FROM subjects
    JOIN exams ON subjects.id = exams.subject_id
    JOIN grades ON exams.id = grades.exam_id
    GROUP BY subjects.id, subjects.name
    ORDER BY average_grade DESC
"""

GET_TOP_STUDENTS_BY_SUBJECT = """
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
    ORDER BY subject
"""

GET_STUDENT_PERFORMANCE = """
    SELECT
        students.name,
        ROUND(AVG(grades.grade), 2) AS average_grade,
        COUNT(grades.id) AS total_exams,
        COUNT(*) FILTER (WHERE grades.grade < 5) AS failed_exams
    FROM students
    JOIN grades
        ON students.id = grades.student_id
    GROUP BY students.id, students.name
    ORDER BY average_grade DESC
"""