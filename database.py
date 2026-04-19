import sqlite3

def get_connection():
    return sqlite3.connect("students.db", check_same_thread=False)

def init_db():
    conn = get_connection()
    c = conn.cursor()

    c.execute("""
    CREATE TABLE IF NOT EXISTS students (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT,
        math INTEGER,
        science INTEGER,
        english INTEGER,
        class TEXT
    )
    """)

    c.execute("""
    CREATE TABLE IF NOT EXISTS users (
        username TEXT,
        password TEXT,
        role TEXT
    )
    """)

    # ADD THIS inside init_db()

    c.execute("""
        CREATE TABLE IF NOT EXISTS attendance (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            student_id INTEGER,
            date TEXT,
            status TEXT
        )
    """)

    c.execute("INSERT OR IGNORE INTO users VALUES ('admin', '1234', 'teacher')")
    c.execute("INSERT OR IGNORE INTO users VALUES ('teacher1', '1234', 'teacher')")
    c.execute("INSERT OR IGNORE INTO users VALUES ('admin1', 'admin123', 'admin')")

    conn.commit()
    conn.close()