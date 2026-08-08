--GRADE MEASUREMENT PER STUDENTS
SELECT 
    s.name,
    AVG(g.grade) AS media
FROM students s
JOIN grades g ON s.id = g.student_id
GROUP BY s.name
ORDER BY media DESC;

--BEST 5 STUDENTS
SELECT 
    s.name,
    AVG(g.grade) AS media
FROM students s
JOIN grades g ON s.id = g.student_id
GROUP BY s.name
ORDER BY media DESC
LIMIT 5;

--MORE DIFFICULT SUBJECTS
SELECT 
    sub.name,
    AVG(g.grade) AS media
FROM subjects sub
JOIN exams e ON sub.id = e.subject_id
JOIN grades g ON e.id = g.exam_id
GROUP BY sub.name
ORDER BY media ASC;

--FAILED STUDENTS
SELECT 
    s.name,
    COUNT(*) AS suspensos
FROM students s
JOIN grades g ON s.id = g.student_id
WHERE g.grade < 5
GROUP BY s.name
ORDER BY suspensos DESC;

--PERFORMANCE PER TEACHER
SELECT 
    t.name,
    AVG(g.grade) AS media
FROM teachers t
JOIN subjects sub ON t.id = sub.teacher_id
JOIN exams e ON sub.id = e.subject_id
JOIN grades g ON e.id = g.exam_id
GROUP BY t.name
ORDER BY media DESC;