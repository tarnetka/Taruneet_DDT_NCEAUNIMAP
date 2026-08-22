import sqlite3
import os


DB_PATH = os.path.join(os.path.dirname(__file__),  "UniMap.db")


def get_connection():
    os.makedirs(os.path.dirname(DB_PATH), exist_ok=True)
    return sqlite3.connect(DB_PATH)

with get_connection() as conn:
        cur = conn.cursor()

cur.execute('''CREATE TABLE IF NOT EXISTS Users (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                username TEXT NOT NULL UNIQUE,
                password TEXT NOT NULL
            )''')

cur.execute("""CREATE TABLE IF NOT EXISTS NCEASubjects (
            NCEAsubjectUD InTEGER PRIMARY KEY AUTOINCREMENT,
            SubjectName TEXT NOT NULL,
            StandardName TEXT NOT NULL,
            Credits INTEGER NOT NULL
            )
            """)


cur.execute("""CREATE TABLE IF NOT EXISTS University_of_MElbourne_courses (
            CourseID INTEGER PRIMARY KEY AUTOINCREMENT,
            CourseName TEXT NOT NULL,
            RequiredRankscore INTEGER NOT NULL,
            RequiredSubjects TEXT NOT NULL
            
            )
            """
)

Maths = ("Mathematics", "Mathematics Standard", 4) 
cur.execute("""INSERT INTO NCEASubjects (SubjectName, StandardName, Credits),
            VALUES (?, ?,?)""", Maths)


Eng = ("English ")


conn.commit()
conn.close()