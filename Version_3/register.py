import tkinter as tk
import auth
import login
'''function works to make the account- registering'''
def register_screen(root):
    
    for widget in root.winfo_children():
        widget.destroy()
        
    root.config(bg="white")
        
    title = tk.Label(
        root, text="Create an Account",
        font=("Helvetica",24,"bold"),
        bg="white", fg="black"
    )
    title.grid(row=0, column=0, columnspan=2, pady=20)
#telling user where to put their username in
    username_label = tk.Label(root, text="Username:",
                              font=("Helvetica",12),
                              fg="black",bg="white")
    
    username_label.grid(row=1, column=0, padx=10, pady=10)
    username_entry = tk.Entry(root,width=30,)
    
    username_entry.grid(row=1,column=1,padx=10,pady=10,)
#telling user where to put their pass in
    password_label = tk.Label(root,text="Password:",font=("Helvetica",12),
        bg="white", fg="black")
    
    password_label.grid(row=2,column=0,padx=10,pady=10)
    
    password_entry= tk.Entry(root, width=30,show="*",)
    
    password_entry.grid(row=2,column=1,padx=10,pady=10)
    
    message = tk.Label(root, text="", bg="white", fg="black")
    message.grid(row=4, column=0, columnspan=2,pady=10)
    
    '''checks whether user's details and creates the new account'''
    def create_account():
        #getting the username and pass entered
        username = username_entry.get()
        password = password_entry.get()
    #checks that its not left empty
        if username == "" or password == "":
            message.config(
                text="Please complete all fields"
            )
            return
        created = auth.register_user(username, password)

        
        if created:
            message.config(
                text="Account created successfully",
                fg="green"
            )
#pass has to have 7 characters
        elif len(password) < 7:
            message.config(
                text="Password too short",
                fg="black"
            )
        else:
            message.config(text="Username already exists", fg="black")
#creates button used to create account or go back to the login page
    created_button = tk.Button(root, text="Create Account", width=20, height=2, command=create_account, bg="white")
    created_button.grid(row=5,column=1,padx=10,pady=15)
    back_button = tk.Button(root,text="Back to login", width=20,height=2,command=lambda: login.login_screen(root))
    back_button.grid(row=6,column=1,padx=10,pady=15)
        
       