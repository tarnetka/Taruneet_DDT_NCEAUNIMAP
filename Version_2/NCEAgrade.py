import tkinter as tk
from tkinter import ttk

def NCEAgrade_screen(root):
    title = tk.Label(root, text="NCEA Standards + Grades", font=("Helvetica", 16, "bold"))
    
    label = tk.Label(root, text="Select your NCEA standards and grades from the list below:", font=("Helvetica", 12))
    #from the database
    standards = []
    
    
    standard_choice = []
    credit_choice = []
    
    for i in range(5):
        frame = tk.Frame(root)
        frame.grid(row=2, column=0, padx=10, pady=5)
        label = tk.Label(frame, text=f"Standard {i+1}:")
        label.grid(row=2, column=0, padx=10, pady=5)
        standard = tk.StringVar()
        dropdown = ttk.Combobox(
            frame, textvariable=standard, values=standards, state="readonly"
             )
        
        dropdown.grid(row=2, column=1, padx=10, pady=5)
        
        standard_choice.append(standard)