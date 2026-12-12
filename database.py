
import sqlite3
from werkzeug.security import generate_password_hash

DATABASE = "campus.db"


def get_connection():
    connection = sqlite3.connect(DATABASE)
    connection.row_factory = sqlite3.Row
    connection.execute("PRAGMA foreign_keys = ON")
    return connection


def initialize_database():
    connection = get_connection()

    connection.executescript("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            username TEXT UNIQUE NOT NULL,
            password TEXT NOT NULL,
            role TEXT NOT NULL,
            usn TEXT UNIQUE,
            email TEXT,
            phone TEXT,
            branch TEXT,
            semester INTEGER,
            active INTEGER DEFAULT 1
        );

        CREATE TABLE IF NOT EXISTS subjects (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            subject_code TEXT UNIQUE NOT NULL,
            subject_name TEXT NOT NULL,
            semester INTEGER NOT NULL,
            credits INTEGER DEFAULT 3,
            teacher_id INTEGER,
            FOREIGN KEY (teacher_id) REFERENCES users(id)
        );

        CREATE TABLE IF NOT EXISTS marks (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            student_id INTEGER NOT NULL,
            subject_id INTEGER NOT NULL,
            internal_marks REAL DEFAULT 0,
            external_marks REAL DEFAULT 0,
            status TEXT DEFAULT 'Pending',
            UNIQUE(student_id, subject_id),
            FOREIGN KEY (student_id) REFERENCES users(id),
            FOREIGN KEY (subject_id) REFERENCES subjects(id)
        );

        CREATE TABLE IF NOT EXISTS attendance (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            student_id INTEGER NOT NULL,
            subject_id INTEGER NOT NULL,
            present INTEGER DEFAULT 0,
            total INTEGER DEFAULT 0,
            UNIQUE(student_id, subject_id),
            FOREIGN KEY (student_id) REFERENCES users(id),
            FOREIGN KEY (subject_id) REFERENCES subjects(id)
        );

        CREATE TABLE IF NOT EXISTS events (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            description TEXT,
            event_date TEXT
        );
    """)

    admin = connection.execute(
        "SELECT id FROM users WHERE role = 'admin' LIMIT 1"
    ).fetchone()

    if not admin:
        connection.execute(
            """
            INSERT INTO users (name, username, password, role)
            VALUES (?, ?, ?, ?)
            """,
            (
                "CampusSync Administrator",
                "admin",
                generate_password_hash("Admin@123"),
                "admin"
            )
        )

    connection.commit()
    connection.close()
