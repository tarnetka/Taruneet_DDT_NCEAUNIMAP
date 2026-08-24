import tkinter as tk
from tkinter import *
import auth 
import homepage
import register

def login_screen(root):
    for widget in root.winfo_children():
        widget.destroy()
        root.config(bg="white")
    root.config(bg="white")
    title = tk.Label(root, text="NCEA UNIMAP", font=("Helvetica", 16, "bold"), fg="black", bg="white")
    title.grid(row=0, column=0, columnspan=2, pady=20)
    
    subtitle = tk.Label(root, text="Login to your account", font=("Helvetica", 12), bg="white",fg="black")
    subtitle.grid(row=1, column=0, padx=10, pady=10)
    
    username_label = tk.Label(root, text="Username:", font=("Helvetica", 12,), bg="white",fg="black")
    username_entry = tk.Entry(root, width=30)
    username_label.grid(row=2, column=0, padx=10, pady=10)
    username_entry.grid(row=2,column=1,padx=10,pady=10,)
    
    password_label = tk.Label(root, text="Password:", font=("Helvetica", 12), bg="white",fg="black")
    password_entry = tk.Entry(root, show="*", width=30)
    password_label.grid(row=3,column=0,padx=10,pady=10)
    password_entry.grid(row=3,column=1,padx=10,pady=10)
    
    error_mess = tk.Label(root, text="", fg="red")
    error_mess.grid(row=5, column=0, pady=10)
    
    
    def login():
        username = username_entry.get()
        password = password_entry.get()
        
        if username =="" or password =="":
            error_mess.config(text="Please enter your username and Password")
            
            return
        
        
        user = auth.verify_login(username, password)
        
        
        if user is not None:
            user_id = user[0]
            username = user[1]
            
            homepage.Home_screen(root, user_id)
            
        else:
            
            error_mess.config(text="""Invalid 
                              username or password. Please try again.""")
            
    submit_button = tk.Button(
        root, text="Submit", width=20,
        height=2,
        command=login, fg="black"
    )
    submit_button.grid(row=6,column=1,padx=10,pady=15)
    
    register_button = tk.Button(
        root, text="Register",
        width=20, height=2 ,
        command=lambda: register.register_screen(root)
    )
    register_button.grid(row=8, column=1, padx=10,pady=15)
    
    
  
            
            
            
            
        
       