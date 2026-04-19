import sqlite3

# ---------------- ADD STUDENT ----------------
def add_student(name, math, science, english, class_name):
    conn = sqlite3.connect("students.db")
    c = conn.cursor()

    c.execute(
        "INSERT INTO students (name, math, science, english, class) VALUES (?, ?, ?, ?, ?)",
        (name, math, science, english, class_name)
    )

    conn.commit()
    conn.close()


# ---------------- GET STUDENTS ----------------
def get_students():
    conn = sqlite3.connect("students.db")
    c = conn.cursor()

    c.execute("SELECT id, name, math, science, english, class FROM students")
    data = c.fetchall()

    conn.close()
    return data


# ---------------- DELETE STUDENT ----------------
def delete_student(student_id):
    conn = sqlite3.connect("students.db")
    c = conn.cursor()

    c.execute("DELETE FROM students WHERE id=?", (student_id,))
    conn.commit()
    conn.close()


# ---------------- UPDATE STUDENT ----------------
def update_student(student_id, math, science, english):
    conn = sqlite3.connect("students.db")
    c = conn.cursor()

    c.execute(
        "UPDATE students SET math=?, science=?, english=? WHERE id=?",
        (math, science, english, student_id)
    )

    conn.commit()
    conn.close()