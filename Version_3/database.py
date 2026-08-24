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
    with get_connection() as conn:
        cur = conn.cursor()
 #stores information about the University of Melbourne course       
        
        cur.execute("""CREATE TABLE IF NOT EXISTS University_of_Melbourne_courses (
            CourseID INTEGER PRIMARY KEY AUTOINCREMENT,
            CourseName TEXT NOT NULL,
            RequiredRankscore INTEGER NOT NULL,
            RequiredSubjects TEXT NOT NULL
            
            )
            """
)
#NCEA subjects tables + grades and  standards
        cur.execute("""CREATE TABLE IF NOT EXISTS NCEASubjects (
            NCEAsubjectID INTEGER PRIMARY KEY AUTOINCREMENT,
            SubjectName TEXT NOT NULL,
            StandardName TEXT NOT NULL,
            Credits INTEGER NOT NULL
)
""")

#creating user table to store user information
        cur.execute("""CREATE TABLE IF NOT EXISTS Users (
            UserID INTEGER PRIMARY KEY AUTOINCREMENT,
            Username TEXT NOT NULL UNIQUE,
            Salt TEXT NOT NULL,
            PasswordHash TEXT NOT NULL
)
""")
#creating table for what course the user saves 
        cur.execute("""CREATE TABLE IF NOT EXISTS Usercourses(
    UsercourseID INTEGER PRIMARY KEY AUTOINCREMENT,
    UserID INTEGER NOT NULL,
    CourseID INTEGER NOT NULL,
    Grade TEXT, 
    FOREIGN KEY (UserID) REFERENCES Users(UserID),
    FOREIGN KEY (CourseID) REFERENCES University_of_Melbourne_courses(CourseID))"""
)
    # this is for the NCEA subjects that the user saves 
        cur.execute("""CREATE TABLE IF NOT EXISTS UserNCEAResults(
            ResultID INTEGER PRIMARY KEY AUTOINCREMENT,
            UserID INTEGER NOT NULL,
            NCEASubjectID INTEGER NOT NULL,
            Grade TEXT,
            FOREIGN KEY (UserID) REFERENCES Users(UsersID),
            FOREIGN KEY (NCEAsubjectID) REFERENCES NCEASubjects(NCEAsubjectID))"""
        )

def save_user_course(user_id, course_id):
    """Saves the selected uni course for a user"""
    
    with get_connection() as conn:
        cur = conn.cursor()
        
        cur.execute("""DELETE FROM UserCourses
                    WHERE UserID = ?""",(user_id,))
        
        cur.execute("""INSERT INTO Usercourses (UserID, CourseID)
                    VALUES (?,?)""",(user_id, course_id))
        
    

        conn.commit()



#adds University of Melbourne courses into the database
def add_university_course(course_name, required_rankscore, required_subjects):
    """Adds University of Melbourne courses into the database"""
    with get_connection() as conn:
        cur = conn.cursor()
        cur.execute("""INSERT INTO University_of_MElbourne_courses 
                    (CourseName, RequiredRankscore, RequiredSubjects)
                    VALUES (?, ?, ?)""", 
                    (course_name, required_rankscore, required_subjects))
        
    conn.commit()

#retrieves all University of Melbourne courses from the database
def get_university_courses():
    """Returns all University of Melbourne courses from the database"""
    with get_connection() as conn:
        cur = conn.cursor()
        
        cur.execute("""SELECT CourseID, CourseName,
                    RequiredRankScore, RequiredSubjects
                    FROM University_of_MElbourne_courses""")
        return cur.fetchall()


create_tables()
"""Creates a list of all the courses"""
def add_default_courses():
    courses = [ 
        ("bachelor of arts", 74, "English"),
        ("bachelor of science", 79,
        "Calculus, English, Biology OR Chemistry OR Physics"),
        ("Bachelor of Commerce", 79, "Calculus, English"),     
        ("Bachelor of Biomedicine", 82, "English, Chemisty, Calculus"),
        ("Bachelor of Design", 74, "None")
    ]
    
    with get_connection() as conn:
        cur = conn.cursor()
        
        for course_name, rank_score, subjects in courses:
            cur.execute(""" 
                        SELECT CourseID
                        FROM University_of_Melbourne_courses
                        WHERE CourseName = ?""", (course_name,))
            
            existing_course = cur.fetchone()
            
            if existing_course is None:
                cur.execute("""INSERT INTO University_of_Melbourne_courses
                            (CourseName, RequiredRankscore, RequiredSubjects)
                            VALUES (?, ?, ?)""",( course_name, rank_score, subjects))
                '''Adds one NCEA Standard into the database'''    
def add_ncea_subject(subject_name, standard_name, credits):
    '''Adds NCEA subjects into the database'''
    
    with get_connection() as conn:
        cur = conn.cursor()
        cur.execute("""INSERT INTO NCEASubjects 
                    (SubjectName, StandardName, Credits)
                    VALUES (?, ?, ?)""", 
                    (subject_name, standard_name, credits))
        conn.commit()
        
'''Gets all the NCEA standards'''       
def get_ncea_subjects():
    with get_connection() as conn:
        cur = conn.cursor()
        cur.execute("""SELECT NCEAsubjectID, SubjectName, StandardName, Credits
                    FROM NCEASubjects""" 
        )
        return cur.fetchall()
'''Creates a list of all the NCEA subjects and standards'''      
def add_default_ncea_standard():
    standards = [
        ("Biology","AS91601",4), 
        ("Biology","As91602",3),
        ("Biology","AS91604",3),
        ("Biology","AS91605",4),
        ("Biology","AS91606",4),
        ("Business","AS91379",4),
        ("Business","AS91380",4),
        ("Business","AS91382",6),
        ("Business","AS91384",9),
        ("Chemistry","AS91388",3), 
        ("Chemistry","AS91389",3), 
        ("Chemistry","AS91390",5), 
        ("Chemistry","AS91391",5),
        ("Chemistry","AS91392",5),
        ("Chemistry","AS91383",3), 
        ("Economics","AS91399",4),
        ("Economics","AS91401",5),
        ("Economics","AS91402",5),
        ("Economics","AS91403",6),
        ("English","AS91472",4),
        ("English","AS91473",4),
        ("English","AS91474",4),
        ("English","AS91478",4),
        ("English","AS91479",4),
        ("Calculus","AS91573",3),
        ("Calculus","AS91575",4),
        ("Calculus","AS91577",5),
        ("Calculus","AS91578",6),
        ("Calculus","AS91579",6),
        ("Physics","AS91521",4),
        ("Physics","AS91523",4),
        ("Physics","AS91524",6),
        ("Physics","AS91525",3),
        ("Physics","AS91526",6),   
    ]
    
    with get_connection() as conn: 
        cur = conn.cursor()
        
        for subject_name, standard_name, credits in standards:
            
            cur.execute("""SELECT NCEAsubjectID
                        From NCEASubjects
                        WHERE StandardName = ?""", (standard_name,))
            
            existing_standard = cur.fetchone()
            if existing_standard is None:
                cur.execute("""INSERT INTO NCEASubjects
                            (SubjectName, StandardName, Credits)
                            VALUES (?, ?, ?)""", (subject_name, standard_name, credits))
                conn.commit()
'''saves what the user is and what they have selected '''             
     
def save_ncea_results(user_id,results):
        with get_connection() as conn:
            cur = conn.cursor()
            
            cur.execute(
                "DELETE FROM UserNCEAResults WHERE UserID = ?",(user_id,)
            )
            for standard_id, grade in results:
                cur.execute("""INSERT INTO UserNCEAResults
                            (UserID, NCEAsubjectID, Grade)
                            VALUES (?,?,?)""",(user_id,standard_id,grade))
            conn.commit()
                                        
# run database

if __name__ == "__main__":
    create_tables()
    add_default_courses()
    add_default_ncea_standard()
    print("NCEA standards added")
    courses = get_university_courses()
    subjects = get_ncea_subjects()
    for subject in subjects:
        print(subjects)
        print(courses)
    
