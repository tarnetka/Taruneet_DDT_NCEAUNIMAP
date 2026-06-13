#import Module 
from tkinter import *
import tkinter as tk
import tkinter.ttk as ttk
from PIL import Image, ImageTk

root=tk.Tk()

#Title of the window
root.config(bg="white")
root.title("NCEA UNIMAP")
#Size of window 
root.geometry("360x500")

frame_header = Frame(root, bg="#b5daff", width=500, height=100, bd=5, relief=RIDGE)
frame_header.grid(row=0, column=1,pady=0, columnspan=5)
frame_header.grid_propagate(False)

# --- Login/logout button ---
login_logout_button = tk.Button(frame_header,
                    text="Login/Logout",
                    font = ("Helvetica 10"),
                    bg="#b5daff")
login_logout_button.grid(row=1, column=2, padx=40, pady=10)


frame_label = Label(frame_header,
                    text="NCEA UNIMAP",
                    font = ("Helvetica 16 bold"),
                    bg="#b5daff")
frame_label.grid(row=0, column=0, padx=60, pady=10)

#-- Dropdown menu for subjects ---
tk.Label(root, text="Select Subject:").grid(row=2, column=0, columnspan=2)
subject = tk.StringVar(value="Mathematics")
subject_menu = ttk.Combobox(
    root, 
    textvariable=subject,
    values=["Mathematics", "English", "Science", "History", "Geography"],
    state="readonly",          # stops users typing their own text
)

 
subject_menu.grid(row=3, column=0, columnspan=2, pady=5)














root.mainloop()
