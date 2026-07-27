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
root.geometry("800x1000")
#the frame for header
frame_header = Frame(root, bg="#b5daff", width=800, height=100, bd=5, relief=RIDGE)
frame_header.grid(row=0, column=1,pady=0, columnspan=5)
frame_header.grid_propagate(False)



#Text on top of frame
frame_label = Label(frame_header,
                    text="NCEA UNIMAP",
                    font = ("Monaco",40),
                    bg="#b5daff")
frame_label.grid(row=0, column=1, padx=15)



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
login_logout_button.grid(row=0, column=0,pady = 50, sticky = "e")


menu_lble = Label(root, text="Menu", font=("Helvetica 14 bold",28), fg = "black", bg="white")
menu_lble.grid(row=3, column=1, sticky="nw", padx=20) 













root.mainloop()
