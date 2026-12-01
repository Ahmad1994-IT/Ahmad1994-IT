"""Run a school assignment workflow against an in-memory SQLite database."""
import json
import sqlite3

SCHEMA = """
PRAGMA foreign_keys = ON;
CREATE TABLE people (
    id INTEGER PRIMARY KEY, name TEXT NOT NULL,
    role TEXT NOT NULL CHECK (role IN ('teacher', 'student'))
);
CREATE TABLE classes (
    id INTEGER PRIMARY KEY, name TEXT NOT NULL,
    teacher_id INTEGER NOT NULL REFERENCES people(id)
);
CREATE TABLE enrolments (
    class_id INTEGER REFERENCES classes(id),
    student_id INTEGER REFERENCES people(id),
    PRIMARY KEY (class_id, student_id)
);
CREATE TABLE assignments (
    id INTEGER PRIMARY KEY, class_id INTEGER NOT NULL REFERENCES classes(id),
    title TEXT NOT NULL
);
CREATE TABLE submissions (
    assignment_id INTEGER REFERENCES assignments(id),
    student_id INTEGER REFERENCES people(id), answer TEXT NOT NULL,
    PRIMARY KEY (assignment_id, student_id)
);
"""


def demo_database():
    db = sqlite3.connect(":memory:")
    db.executescript(SCHEMA + """
        INSERT INTO people VALUES (1, 'Teacher A', 'teacher'),
            (2, 'Student A', 'student'), (3, 'Student B', 'student'),
            (4, 'Teacher B', 'teacher'), (5, 'Student C', 'student');
        INSERT INTO classes VALUES (10, 'Digital Literacy', 1);
        INSERT INTO enrolments VALUES (10, 2), (10, 3);
    """)
    return db


def publish_assignment(db, teacher_id, class_id, title):
    with db:
        result = db.execute("""
            INSERT INTO assignments (class_id, title)
            SELECT id, ? FROM classes WHERE id = ? AND teacher_id = ?
        """, (title, class_id, teacher_id))
        if not result.rowcount:
            raise PermissionError("Only the class teacher can publish assignments.")
        return result.lastrowid


def submit_assignment(db, student_id, assignment_id, answer):
    with db:
        result = db.execute("""
            INSERT INTO submissions (assignment_id, student_id, answer)
            SELECT a.id, e.student_id, ? FROM assignments a
            JOIN enrolments e ON e.class_id = a.class_id
            WHERE a.id = ? AND e.student_id = ?
            ON CONFLICT (assignment_id, student_id)
            DO UPDATE SET answer = excluded.answer
        """, (answer, assignment_id, student_id))
        if not result.rowcount:
            raise PermissionError("Only enrolled students can submit to this assignment.")


def assignment_status(db, teacher_id, assignment_id):
    owner = db.execute("""
        SELECT c.teacher_id FROM assignments a
        JOIN classes c ON c.id = a.class_id WHERE a.id = ?
    """, (assignment_id,)).fetchone()
    if owner != (teacher_id,):
        raise PermissionError("Only the class teacher can view this report.")
    rows = db.execute("""
        SELECT p.name, s.student_id IS NOT NULL FROM assignments a
        JOIN enrolments e ON e.class_id = a.class_id
        JOIN people p ON p.id = e.student_id
        LEFT JOIN submissions s ON s.assignment_id = a.id AND s.student_id = e.student_id
        WHERE a.id = ? ORDER BY p.id
    """, (assignment_id,))
    return [{"student": name, "submitted": bool(submitted)} for name, submitted in rows]


if __name__ == "__main__":
    db = demo_database()
    assignment = publish_assignment(db, 1, 10, "Explain multi-factor authentication")
    submit_assignment(db, 2, assignment, "Combine independent factors.")
    print(json.dumps(assignment_status(db, 1, assignment), indent=2))
    db.close()
