import tkinter as tk 
from tkinter import *


degrees = ["Bachelor of Arts", 
           "Bachelor of Science", 
           "Bachelor of Engineering",
           "Bachelor of Commerce",]




def UoM_screen(root):
    UoM_title = Label(root, text="University of degrees")
    UoM_title.grid(row=0, column=0, padx=10)
    explore_deg = tk.Label(root, text="Explore University Degrees", font=("Helvetica 14 bold",28), fg = "black", bg="#b5daff")
    explore_deg.grid(row=2, column=1, sticky="nw", padx=20)
    
    
    def show_arts():
        arts_info = tk.Frame(root)
        if arts_info.winfo_ismapped():
            arts_info.grid_remove()
            arts_button.config(text="Bachelor of Arts")
        else:
            arts_info.grid(row=3, column=0, padx=20, pady=10)
            arts_button.config(text="Bachelor of Arts ")
            arts_button = tk.Button(root, text="Bachelor of Arts (BA) - Information", command=show_arts)
            arts_button.grid(row=3, column=0, padx=20, pady=10)
            tk.Label(arts_info, text="Duration: 3 yeards").grid(row=0, column=0, sticky="w")
            tk.Label(arts_info, text="Majors: Humanities, Social Sciences, Arts").grid(row=1, column=0, sticky="w")     
            show_arts()   
    
    def show_science():
        science_info = tk.Frame()  
        if science_info.winfo_ismapped():
            science_info.grid_remove()
            science_button.config(text="Bachelor of Science")
        else:
            science_info.grid(row=4, column=0, padx=20, pady=10)
            science_button.config(text="Bachelor of Science ")  
            science_button = tk.Button(root, text="Bachelor of Science (BSc) - Information", command=show_science)
            science_button.grid(row=4, column=0, padx=20, pady=10)
            tk.Label(science_info, text="Duration: 3 years").grid(row=3, column=0, sticky="s")
            show_science()
    
    
    def show_engineering():
        engineering_info = tk.Frame(root)
        if engineering_info.winfo_ismapped():
            engineering_info.grid_remove()
            engineering_button.config(text="Bachelor of Engineering")
        else:
            engineering_info.grid(row=5, column=0, padx=20, pady=10)
            engineering_button.config(text="Bachelor of Engineering ")
            engineering_button = tk.Button(root, text="Bachelor of Engineering", command=show_engineering)
            engineering_button.grid(row=5, column=0, padx=20, pady=10)
            show_engineering()
    
    def show_commerce():
        commerce_info = tk.Frame(root)
        if commerce_info.winfo_ismapped():
            commerce_info.grid_remove()
            commerce_button.config(text="Bachelor of Commerce")
        else:
            commerce_info.grid(row=6, column=0, padx=20, pady=10)
            commerce_button.config(text="Bachelor of Commerce ")
            commerce_button = tk.Button(root, text="Bachelor of Commerce", command=show_commerce)
            commerce_button.grid(row=6, column=0, padx=20, pady=10)
            show_commerce()



    


    
