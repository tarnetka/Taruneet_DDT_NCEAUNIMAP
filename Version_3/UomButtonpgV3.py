import tkinter as tk
from tkinter import *
import database
import homepage

'''displays the UoM degree selection page'''
def UoM_screen(root, user_id):
    for widget in root.winfo_children():
        widget.destroy()
    root.config(bg="white")
    root.geometry("650x750")
    
    frame_header = Frame(root,bg="#b5daff", height=100, width=650, bd=3,relief=RIDGE)
    frame_header.grid(row=0, column=0, columnspan=2, sticky="ew")
    frame_header.grid_propagate(False)
    
    title = Label(frame_header, text="Explore University Degrees", 
                  font=("Helvetica",22,"bold"), bg ="#b5daff", fg="black")
    title.grid(row=0,column=0,columnspan=2,padx=20,pady=25)
    
    message = Label(root, text="", bg="white", fg="black",font=("Helvetica",11,"bold")
    )
    message.grid(row=1,column=0,columnspan=2,pady=5)
    
#creates frame where information about selected degree = displayed
    info_frame = Frame(root,bg="white",bd=2,relief=RIDGE)
    info_frame.grid(row=8, column=0, columnspan=2,padx=20,pady=10, sticky="ew")
    
    info_label = Label(info_frame, text="Click a degree to view information",
                       bg="white",fg="black", font=("Helvetica",11))
    info_label.grid(row=0,column=0,padx=10,pady=10)
    
    
    '''Function displays information about the selected uni course'''
    def show_info(course_name,rank_score, required_subjects):
        duration = "3 Years"
        description = "No description"
        if course_name == "bachelor of arts":
            description = "A flexible degree covering humanities, social sciences, languages, history and media."
        elif course_name == "bachelor of science":
            description = "A science degree covering areas such as biological, physical, mathematical and environmental sciences."
        elif course_name == "Bachelor of Commerce ":
            description = "Focuses on business, finance, economics and management."
        elif course_name == "Bachelor of Biomedicine ":
            description = "Focuses on human biology, molecular science and medical research."
        elif course_name == "Bachelor of Design ":
            description = "Combines creative design, digital tools and the built environment."
            
        info_label.config(text=f"{course_name}\n\n"
                          f"Duration: {duration}\n\n"
                          f"{description}\n\n" 
                          f"Required Rank Score: {rank_score}\n\n" 
                          f"Required Subjects: {required_subjects}"
        )

    def selected_course(course_id, course_name):
    #attempts to save the selected course to database if
            if database.save_user_course(user_id, course_id): 
                message.config(
                    text=f"{course_name} selected!",
                    fg="black"
                )
            else:
                message.config(
                    text="You have already selected this degree",
                    fg="black"
                )
                
    courses = database.get_university_courses()
    current_row = 2 
     
    for course_id, course_name, rank_score, required_subjects in courses:
        degree_button = Button(
            root,text=course_name, width=20,height=2,bg="white",fg="black",font=("Helvetica",12,"bold")
,command=lambda name=course_name, score=rank_score, subjects=required_subjects:
    show_info(name,score,subjects)
)
        degree_button.grid(row=current_row,column=0,padx=20,pady=5)
        
        selection_button = Button(root, text="Select", width=10, height=2, bg="#b5daff",
                                  fg="black",
                                  command=lambda cid=course_id,name=course_name:
            selected_course(cid,name))
        selection_button.grid(row=current_row,column=1,padx=10,pady=5)
        
        current_row +=1
        
        tk.Button(
        root,
        text="Back",
        width=15,
        height=2,
        bg="white",
        font=("Helvetica", 11, "bold"),
        command=lambda: homepage.Home_screen(root, user_id)
    ).grid(
        row=7,
        column=0,
        columnspan=2,
        pady=20
    )
            
        
        