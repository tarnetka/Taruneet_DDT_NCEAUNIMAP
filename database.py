import sqlite3
conn = sqlite3.connect('UniMap.db')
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


conn.commit()
conn.close()

    
               
        

