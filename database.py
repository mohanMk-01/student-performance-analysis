import sqlite3

def connect_db():
    conn = sqlite3.connect("students.db")
    return conn

def create_table():
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS students (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            total REAL,
            percentage REAL,
            grade TEXT
        )
    """)

    conn.commit()
    conn.close()

create_table()

print("Database created successfully!")

def save_student(name, total, percentage, grade):
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO students (name, total, percentage, grade)
        VALUES (?, ?, ?, ?)
    """, (name, total, percentage, grade))

    conn.commit()
    conn.close()

    print("Student saved to database successfully!")
def get_students():
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM students")

    records = cursor.fetchall()

    conn.close()

    return records
def search_student(name):
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute(
        "SELECT * FROM students WHERE name = ?",
        (name,)
    )

    record = cursor.fetchone()
    conn.close()

    return record
def update_student(name, total, percentage, grade):
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
        UPDATE students
        SET total = ?, percentage = ?, grade = ?
        WHERE name = ?
    """, (total, percentage, grade, name))

    conn.commit()
    updated = cursor.rowcount
    conn.close()

    return updated
    def delete_student(name):
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute(
        "DELETE FROM students WHERE name = ?",
        (name,)
    )

    conn.commit()
    deleted = cursor.rowcount
    conn.close()

    return deleted
