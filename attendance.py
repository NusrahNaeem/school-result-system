import sqlite3

# MARK ATTENDANCE
def mark_attendance(student_id, date, status):
    conn = sqlite3.connect("students.db")
    c = conn.cursor()

    c.execute(
        "INSERT INTO attendance (student_id, date, status) VALUES (?, ?, ?)",
        (student_id, date, status)
    )

    conn.commit()
    conn.close()


# GET ALL ATTENDANCE
def get_attendance():
    conn = sqlite3.connect("students.db")
    c = conn.cursor()

    c.execute("""
        SELECT students.id, students.name, attendance.date, attendance.status
        FROM attendance
        JOIN students ON attendance.student_id = students.id
    """)

    data = c.fetchall()
    conn.close()
    return data


# 📊 ATTENDANCE %
def get_attendance_percentage(student_id):
    conn = sqlite3.connect("students.db")
    c = conn.cursor()

    c.execute(
        "SELECT COUNT(*) FROM attendance WHERE student_id=?",
        (student_id,)
    )
    total = c.fetchone()[0]

    c.execute(
        "SELECT COUNT(*) FROM attendance WHERE student_id=? AND status='Present'",
        (student_id,)
    )
    present = c.fetchone()[0]

    conn.close()

    if total == 0:
        return 0

    return round((present / total) * 100, 2)


# 📅 MONTHLY REPORT
def get_monthly_attendance(student_id, month):
    conn = sqlite3.connect("students.db")
    c = conn.cursor()

    c.execute(
        """
        SELECT date, status FROM attendance
        WHERE student_id=? AND date LIKE ?
        """,
        (student_id, f"{month}%")   # e.g. "2026-04%"
    )

    data = c.fetchall()
    conn.close()
    return data