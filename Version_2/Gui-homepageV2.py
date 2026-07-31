from tkinter import *
import tkinter as tk
import tkinter.ttk as ttk
from PIL import Image, ImageTk
import time

''''''
root=tk.Tk()
#Title of the window
root.config(bg="white")
root.title("NCEA UNIMAP")
#Size of window 
root.geometry("500x700")
subjects = ["UoM Requirements", "Ncea Subjects", "UoM Courses", "NCEA - Standards"]
#the frame for header
frame_header = Frame(root, bg="#b5daff", width=500, height=100, bd=5, relief=RIDGE)
frame_header.grid(row=0, column=0,sticky="ew", columnspan=5)
frame_header.grid_propagate(False)

frame_header.grid_columnconfigure(0, weight=1)
frame_header.grid_columnconfigure(1, weight=1)
frame_header.grid_columnconfigure(2, weight=1)

#Text on top of frame
frame_label = Label(frame_header,
                    text="NCEA UNIMAP",
                    font = ("Monaco",40),
                    bg="#b5daff")
frame_label.grid(row=0, column=1)
frame_logo = Image.open("images/logo.png")



def popup():
    login_window = tk.Toplevel(root)
    login_window.title("login")
    login_window.geometry("300x200")
    
    
    tk.Label(login_window, text = "Username").grid(pady=5)
    username = tk.Entry(login_window)
    username.grid(row=0, column = 1, pady=15)
    
      
    tk.Label(login_window, text = "Password").grid(pady=5)
    password = tk.Entry(login_window)
    password.grid(row=0, column = 1, pady=15) 
    
    tk.Button(login_window, text = "login")
    tk.Button(login_window, text = "Close", command = login_window.destroy).grid(row=2, column=1)
    
    
"This is my log-in/logout button"
login_logout_button = tk.Button(frame_header,
                    text="Login/Logout",
#fg is the text colour, bg is the background colour
                   bg="white", fg="black",
#highlightbackground is the colour of the border around the button
                   highlightbackground="#b5daff", command = popup)
login_logout_button.grid(row=0, column=0,padx=0, sticky = "w")


frame_2 = Frame(root, bg="white")
frame_2.grid(row=2, column=0, columnspan=5)


menu_lble = Label(frame_2, text="Menu", font=("Helvetica 14 bold",28), fg = "black", bg="white")
menu_lble.grid(row=2, column=1, sticky="nw", padx=10, pady = 20) 

'''This is my search scroll bar'''
frame_2 = Frame(root, bg="white")
frame_2.grid(row=2, column=0, pady=20, columnspan=2)

listbox= Listbox(frame_2, width=30, height=10, bg="white", fg="black", font=("Helvetica 12"))
listbox.grid(row=0, column=0, padx=10)

scrollbar = Scrollbar(frame_2, orient="vertical")
scrollbar.config(command=listbox.yview)

for subject in subjects:
    listbox.insert(END, subject)

def search():
    search_text = search_bar.get().lower()
    listbox.delete(0, END)
    
    for subject in subjects:
        if search_text in subject.lower():
            listbox.insert(END, subject)
    
    if listbox.size() == 0:
        listbox.insert(END, "No results found.")
    

search_bar = Entry(root, width=30)
search_bar.grid(row=1, column=1, padx=20)

search_button = Button(
        root, 
        text="Search",
        command=search,
        highlightbackground="white",
    )
search_button.grid(row=1, column=2, padx=20)



















root.mainloop()
