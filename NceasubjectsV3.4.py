import tkinter as tk 
from tkinter import *
from tkinter import ttk
import database


standard = database.get_university_courses()

def NCEAsub_screen(root,user_id):
    for widget in root.winfo_children():
        widget.destroy
    frame_header = Frame(root,bg="#b5daff", height=100, width=900, bd=3,relief=RIDGE)
    frame_header.grid(row=0, column=0, columnspan=2, sticky="ew")
    frame_header.grid_propagate(False)
    
    title = Label(frame_header, text="NCEA Standards and Grades", 
                  font=("Helvetica",22,"bold"), bg ="#b5daff", fg="black")
    title.grid(row=0,column=0,columnspan=2,padx=20,pady=25)
    
    
    instruction = tk.Label(root, text="Select your NCEA subjects from the list below:", font=("Helvetica", 12,),fg="black")
    instruction.grid(row=1, column=0, padx=10, pady=10, columnspan=3)
    message = tk.Label(root,text="", font=("Helvetica",11,"bold"))
    message.grid(row=9,column=0,columnspan=3)
    
    ncea_data = database.get_ncea_subjects()
    
    subject = []
    
    for row in ncea_data:
        if row[1] not in subject:
            subject.append(row[1])
    subject_vars = []
    standard_var=[]
    grade_vars=[]
    
    tk.Label(root, text="standard", font=("Helvetica",11,"bold")
    ).grid(row=2,column=0,padx=10)
    
    tk.Label(root, text="credits", font=("Helvetica",11,"bold")
    ).grid(row=2, column=1, padx=10)
    
    tk.Label(root, text="Grade", font=("Helvetica",11,"bold")
    ).grid(row=2, column=2, padx=10)
    
    for i in range(5):
        subject_vars = tk.StringVar()
        grade_vars= tk.StringVar()
        
    standard_box = ttk.Combobox(
        root,textvariable=standard_var, state="readonly", width=25)
    standard_box.grid(row=i+3,column=0,padx=10,pady=7)
    
    credit_label = tk.Label(root, text="", width=10)
    credit_label.grid(row=i+3, column=1,padx=10)
    
    
    grade_box = ttk.Combobox(root, textvariable=grade_vars,
                             values=["Exellence",
                                     "Merit",
                                     "Achieved",
                                     "Not Achieved"], 
                             state="readonly", width=15)
    grade_box.grid(row=i+3,column=2,padx=10,pady=7)
    
    def save_results():
        results = []
        for i in range(5):
            selected_standard = standard_var[i].get()
            selected_grade = grade_vars[i].get()
            
            if selected_standard == "" or selected_grade == "":
                message.config(text="Please complete all 5 rows.", fg="black")
                return
        
        
        for row in ncea_data:
            standard_name = row[1] + "-"+ row[2]
            if standard_name == selected_standard:
                ncea_subject_id = row[0]
                credits = row[3]
                
                results.append((ncea_subject_id, selected_grade))
                break
            
            
        database.save_ncea_results(user_id,results)
        message.config(text="Your NCEA RESULTS have been saved", fg="black")
        
        save_button = tk.Button(root,text="Save Results", width=20, height=2, bg="#b5daff", font=("Helvetica",12,"bold"), command=save_results)
        save_button.grid(row=8,column=0,columnspan=3,pady=20)
                                
     