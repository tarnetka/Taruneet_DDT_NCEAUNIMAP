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
    
    subject = database.get_ncea_subjects()
    
    subject_name = []
    
    for subject in subject:
        subject_name = subject[1]
        
        if subject_name not in subject_name:
            subject_name.append(subject_name)
            
    subject_var = StringVar()
    subject_dropdown = ttk.Combobox(
        root, textvariable=subject_var,values=subject_name, state="readonly",width=30
    )
    subject_dropdown.grid(row=2,column=0,padx=10,pady=10)
    
    selected_label=Label(
        root,text="", bg="white", fg="green", font=("Helvetica",11,"bold")    )
    selected_label.grid(row=3,column=0,columnspan=2,pady=10)
    
    def show_standards():
        selected_subject = subject_var.get()
        
        if selected_subject =="": 
            selected_subject.config(
                text="Please select a subject", fg="black"
            )
        
        else:
            selected_label.config(text=f"{selected_subject} selected!", fg="green")
            
        select_button = Button(root,text="select subjects",
                               width=20, height=2, bg="#b5daff", fg="black", font=("Helvetica", 12,"bold"),
                               command=selected_subject)
        select_button.grid(row=4,column=0,padx=10,pady=10)
        
    
    
    

    
    