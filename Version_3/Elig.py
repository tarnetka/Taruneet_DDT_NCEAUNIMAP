import tkinter as tk
import database
import homepage

'''works to display the user's university eligibility'''
def elig_screen(root, user_id):

    # it clears the current page
    for widget in root.winfo_children():
        widget.destroy()
    root.config(bg="white")

    frame_header = tk.Frame(root,bg="#b5daff",height=100,width=900,
                            bd=3, relief = "ridge")
    
    frame_header.grid(row=0,column=0,columnspan=2,sticky="ew")
    frame_header.grid_propagate(False)
#the title of the page
    elig_title = tk.Label( frame_header, text="University Eligibility",
                          font=("Helvetica", 22, "bold"),
                          bg="#b5daff", fg="black")

    elig_title.grid(row=0,column=0,padx=20,pady=25)
#stores the number of rank score point from the UoM
    grade_points = {"Excellence": 5,"Merit": 3.5,
                    "Achieved": 2.5,"Not Achieved": 0}
                    
    #connects to the database to find  the courses 
    # that are like selected by the user              
    with database.get_connection() as conn:

        cur = conn.cursor()
#finding the selected course and the rank score from the database and 
#matching to the user's selection and their saved course
        cur.execute("""
            SELECT University_of_Melbourne_courses.CourseName,
                   University_of_Melbourne_courses.
                   RequiredRankscore
            FROM University_of_Melbourne_courses
            JOIN Usercourses
            ON University_of_Melbourne_courses.CourseID
            = Usercourses.CourseID
            WHERE Usercourses.UserID = ?
        """, (user_id,))

        course = cur.fetchone()
#checks whether the user even selected a course
    if course is None:

        tk.Label(root,
                 text="You have not selected a university course.",
            bg="white",fg="red",font=("Helvetica", 12, "bold")).grid(row=1,
                        column=0,columnspan=2,pady=3)

        return
#Name of the course and the rank score via from the database
    course_name = course[0]
    required_score = course[1]


#connects to the database to get the user's saved NCEA results
    with database.get_connection() as conn:

        cur = conn.cursor()
#the credits and the grades for NCEA standar
        cur.execute("""
            SELECT NCEASubjects.Credits,UserNCEAResults.Grade
                  FROM UserNCEAResults
                  JOIN NCEASubjects
                  ON UserNCEAResults.NCEASubjectID = NCEASubjects.NCEASubjectID
                  WHERE UserNCEAResults.UserID = ?""", (user_id,))

        results = cur.fetchall()

#makes sure that the user's rank score is at zero
    rank_score = 0

    for credits, grade in results:
        if grade in grade_points: #checks that the grade is in the dictionary
            rank_score += credits * grade_points[grade] #calculating


#displays what is selected via the user
    tk.Label(root,text="Selected Course:",bg="white", 
                font=("Helvetica", 12, "bold")).grid(row=1,column=0,
                                columnspan=2, pady=(20, 5))

    tk.Label(root,text=course_name,bg="white",
             font=("Helvetica", 14, "bold")).grid(
            row=2,column=0,columnspan=2,pady=5)
#calculated rank score from users ncea results 
    tk.Label(root,text=f"Your Rank Score: {rank_score:g}",
             bg="white",font=("Helvetica", 14, "bold")).grid(row=3,
                                    column=0,columnspan=2,pady=10)
    # the rankscore that user requires
    tk.Label(root,text=f"Required Rank Score: {required_score}",
        bg="white",font=("Helvetica", 12)).grid(row=4,
                        column=0,columnspan=2,pady=5)

    if rank_score >= required_score: #compares 
        #user's rankscore with the required one

        result_text = "ELIGIBLE"
        result_colour = "blue"

        difference = rank_score - required_score #calculating

        explanation = (f"You meet the required rank score.\n"
                       f"You are {difference:g} points above the requirement.")

    else:

        result_text = "NOT ELIGIBLE" 
        #user does not reach rank score
        result_colour = "red"

        difference = required_score - rank_score

        explanation = (f"You do not currently meet the required rank score.\n"
                       #displays the difference in score
                       f"You need {difference:g} more points.") 

#tells user the overall result - eligible or not
    tk.Label(root,text=result_text,bg="white",fg=result_colour,
             font=("Helvetica", 22, "bold")).grid(row=5,
                        column=0,columnspan=2,pady=15)
#explanation as to why they are elig or not
    tk.Label(root,text=explanation,bg="white",
             font=("Helvetica", 11),).grid(row=6,column=0,
                        columnspan=2,pady=5)

#backbutton
    tk.Button(root,text="Back",width=15,height=2,
              bg="white",font=("Helvetica", 11, "bold"),
    command=lambda: homepage.Home_screen(root, user_id)).grid(row=7,
                                    column=0,columnspan=2,pady=20)