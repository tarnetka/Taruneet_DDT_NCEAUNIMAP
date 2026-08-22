import tkinter as tk 
from tkinter import *
from tkinter import ttk


def NCEAsub_screen(root):
    NCEAsub_title = tk.Label(root, text="NCEA Subjects"
                         , font=("Helvetica", 16, "bold"))
    NCEAsub_title.grid(row=0, column=0, padx=10, pady=10)
    
    instruction = tk.Label(root, text="Select your NCEA subjects from the list below:", font=("Helvetica", 12))
    instruction.grid(row=1, column=0, padx=10, pady=10)
    
    
    
    subjects = ["English", "Calculus", "Physcis", "Chemistry", "Biology", "Business", "Economics"]
    subject_choice = []

    
    for i in range(5):
        frame = tk.Frame(root)
        frame.grid(row=2, column=0, padx=10, pady=5)
        label = tk.Label(frame, text=f"Subject {i+1}:")
        label.grid(row=2, column=0, padx=10, pady=5)
        subject = tk.StringVar()
        dropdown = ttk.Combobox(
            frame, textvariable=subject, values=subjects, state="readonly"
             )
        
        dropdown.grid(row=2, column=1, padx=10, pady=5)
        
        subject_choice.append(subject)
        
    for i in range(5):
        frame = tk.Frame(root)
        frame.grid(row=3, column=0, padx=10, pady=5)
        label = tk.Label(frame, text=f"Subject {i+1}:")
        label.grid(row=3, column=0, padx=10, pady=5)
        subject = tk.StringVar()
        dropdown = ttk.Combobox(
            frame, textvariable=subject, values=subjects, state="readonly"
             )
        
        dropdown.grid(row=2, column=1, padx=10, pady=5)
        
        subject_choice.append(subject)
        
        
        
        
    
    
    

    
    