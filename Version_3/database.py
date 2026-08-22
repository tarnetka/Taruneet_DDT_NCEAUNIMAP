import sqlite3
import os


DB_PATH = os.path.join(os.path.dirname(__file__),
                       "UniMap.db")

#connection to the UniMap Database like the location
def get_connection():
    """Creates and returns a connection to the UniMap Database"""
    os.makedirs(os.path.dirname(DB_PATH), exist_ok=True)
    return sqlite3.connect(DB_PATH)

def create_tables():
    """Creating the databse tables if they do not already exist"""
with get_connection() as conn:
        cur = conn.cursor()


#stores information about the University of Melbourne course
cur.execute("""CREATE TABLE IF NOT EXISTS University_of_MElbourne_courses (
            CourseID INTEGER PRIMARY KEY AUTOINCREMENT,
            CourseName TEXT NOT NULL,
            RequiredRankscore INTEGER NOT NULL,
            RequiredSubjects TEXT NOT NULL
            
            )
            """
)
#adds University of Melbourne courses into the database
def add_university_course(course_name, required_rankscore, required_subjects):
    """Adds University of Melbourne courses into the database"""
    with get_connection() as conn:
        cur = conn.cursor()
        cur.execute("""INSERT INTO University_of_MElbourne_courses 
                    (CourseName, RequiredRankscore, RequiredSubjects)
                    VALUES (?, ?, ?)""", 
                    (course_name, required_rankscore, required_subjects))
        
        add_university_course(
            "bachelor of arts", 74, "English"
        )
        add_university_course(
            "bachelor of science", 79,
            "Calculus, English, Biology OR Chemistry OR Physics"
        )   
        add_university_course(
            "Bachelor of Commerce", 79, "Calculus, English"     
        )    
        add_university_course(
            "Bachelor of Biomedical", 82, "English, Chemisty, Calculus"
        )
        add_university_course(
            "Bachelor of Design", 74, "None"
        )
#retrieves all University of Melbourne courses from the database
def get_university_courses():
    """Returns all University of Melbourne courses from the database"""
    with get_connection() as conn:
        cur = conn.cursor()
        
        cur.execute("""SELECT CourseID, CourseName,
                    RequiredRankScore, RequiredSubjects
                    FROM University_of_MElbourne_courses""")
        return cur.fetchall()
courses = get_university_courses()
print(courses)

create_tables()


cur.execute("""CREATE TABLE IF NOT EXISTS NCEASubjects (
            NCEAsubjectUD InTEGER PRIMARY KEY AUTOINCREMENT,
            SubjectName TEXT NOT NULL,
            StandardName TEXT NOT NULL,
            Credits INTEGER NOT NULL
            )
            """)






        


conn.commit()
conn.close()