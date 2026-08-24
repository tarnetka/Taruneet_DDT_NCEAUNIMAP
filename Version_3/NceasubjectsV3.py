import tkinter as tk 
from tkinter import *
from tkinter import ttk
import database
import homepage


standard = database.get_university_courses()
'''function displays the NCEA subjects,standards and grade'''
def NCEAsub_screen(root,user_id):
    #used to make sure there is nothing on this page
    for widget in root.winfo_children():
        widget.destroy()
        
#the header of this page in a frame
    frame_header = Frame(root,bg="#b5daff", height=100,
                         width=900, bd=3,relief=RIDGE)
    frame_header.grid(row=0, column=0, columnspan=2, sticky="ew")
    frame_header.grid_propagate(False)
    
    title = Label(frame_header, text="NCEA Standards and Grades", 
                  font=("Helvetica",22,"bold"), bg ="#b5daff", fg="black", )
    title.grid(row=0,column=0,columnspan=2,padx=20,pady=25)
    
#what the label of the top of page is 
    instruction = tk.Label(root, 
                     text="Select your NCEA subjects from the list below:", 
                           font=("Helvetica", 12,),fg="white")
    
    instruction.grid(row=1, column=0, padx=10, pady=10, columnspan=3)
    
    message = tk.Label(root,text="", font=("Helvetica",11,"bold"))
    message.grid(row=9,column=0,columnspan=3)
    
    standards_frame = Frame(root)
    standards_frame.grid(row=2, column=0,columnspan=3,padx=20,pady=10)
    
#gets NCEA information from the database
    ncea_data = database.get_ncea_subjects()
    
    subject = []
    
    for row in ncea_data:
        if row[1] not in subject:
            subject.append(row[1])
            
#stores the dropdown variables, using empty lists    
    subject_vars = []
    standard_vars=[]
    grade_vars=[]
#stores each standard dropdown so its values 
# = be changed when subject = selected
    standard_boxes = []
    
    '''Function changes the standard when each subject is selected'''
    def change_standard(event, number):
#gets the subject selected in the current row
        selected_subject = subject_vars[number].get()
        
        standards = []

#searches the database for standards for that sub
        for row in ncea_data:
            if row[1] == selected_subject:
                standards.append(row[2])
#updating like the standard dropdown for the current row              
        standard_boxes[number]["values"] = standards
                
     
    '''function used to save input from user
    the users choices - like validates'''
    def save():
        
        results = []
    #looping through each of 5 rows
        for i in range(5):
            selected_subject = subject_vars[i].get()
            selected_standard = standard_vars[i].get()
            selected_grade = grade_vars[i].get()
            #checking whether all 3 dropdowns= complete
            if (
                selected_subject == ""
                or selected_standard ==""
                or selected_grade ==""
                
            ): 
                message.config(
                    text="Please complete all 5 rows.",
                    fg="black"
                )
                return
        #searches through database for selected standard
            for row in ncea_data:

                if (
                    row[1] == selected_subject
                    and row[2] == selected_standard):
            #from database gets the selected NCEA standard ID
                    ncea_id = row[0]

                    results.append((ncea_id, selected_grade))
                    
                    break # stops the loop 
                #once correct standard = found
                    
        database.save_ncea_results(user_id,results)
            
        message.config(text="Results saved!", fg="green")
   
            
    tk.Label(root, text="Subject", font=("Helvetica",11,"bold")
    ).grid(row=2,column=0,padx=10)
    
    tk.Label(root, text="Standard", font=("Helvetica",11,"bold")
    ).grid(row=2, column=1, padx=10)
    
    tk.Label(root, text="Grade", font=("Helvetica",11,"bold")
    ).grid(row=2, column=2, padx=10)
    

    
    for i in range(5):
        subject_var = tk.StringVar()
        grade_var= tk.StringVar()
        standard_var = tk.StringVar()
        
        subject_vars.append(subject_var)
        standard_vars.append(standard_var)
        grade_vars.append(grade_var)
    #creating subjectdropdwon
        subject_box = ttk.Combobox(root,textvariable=subject_var,
            values=subject,state="readonly", width=20 )
        
        subject_box.grid(row=i+3, column=0, padx=5, pady=5)
        subject_box.bind("<<ComboboxSelected>>",lambda event,
                         number=i: change_standard(event, number))
        standard_box = ttk.Combobox(root,textvariable=standard_var,
                                    state="readonly", width=20)
        
        standard_box.grid(row=i + 3, column=1, padx=5, pady=5)
        
        standard_boxes.append(standard_box)
        
        grade_box = ttk.Combobox(root,textvariable=grade_var,
                    values=["Excellence", "Merit", "Achieved", "Not Achieved"],
                    state="readonly", width=15)
        grade_box.grid(row=i + 3, column=2, padx=5, pady=5)
        
    tk.Button(root,text="Save",command=save).grid(row=8, column=0,
                                columnspan=3, pady=15) 
    
    tk.Button(root, text="Back",width=15,height=2, bg="white", fg="Black",
              command=lambda :homepage.Home_screen(root,user_id)).grid(row=9,
                                     column=0,columnspan=3, pady=10)
                                                          