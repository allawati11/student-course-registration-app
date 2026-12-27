import sqlite3

DB_NAME = "students.db"

def get_connection():
    conn = sqlite3.connect(DB_NAME)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    conn = get_connection()
    conn.execute("""
        CREATE TABLE IF NOT EXISTS registrations (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            student_id TEXT UNIQUE NOT NULL,
            full_name TEXT NOT NULL,
            email TEXT NOT NULL,
            age INTEGER NOT NULL,
            module TEXT NOT NULL,
            reg_date TEXT NOT NULL
        )
    """)
    conn.commit()
    conn.close()

def student_id_exists(student_id):
    conn = get_connection()
    row = conn.execute(
        "SELECT 1 FROM registrations WHERE student_id = ?",
        (student_id,)
    ).fetchone()
    conn.close()
    return row is not None

def add_registration(student_id, full_name, email, age, module, reg_date):
    conn = get_connection()
    conn.execute(
        """
        INSERT INTO registrations (student_id, full_name, email, age, module, reg_date)
        VALUES (?, ?, ?, ?, ?, ?)
        """,
        (student_id, full_name, email, age, module, reg_date)
    )
    conn.commit()
    conn.close()

def get_all_registrations():
    conn = get_connection()
    rows = conn.execute(
        "SELECT * FROM registrations ORDER BY id DESC"
    ).fetchall()
    conn.close()
    return rows
