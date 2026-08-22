
from tkinter import *
import tkinter as tk
import tkinter.ttk as ttk
from PIL import Image, ImageTk
import time 
import UomButtonpgV3
import NCEAsub 
import NCEAgrade
import Elig



root= tk.Tk()

root.config(bg="white")
root.title("NCEA UNIMAP")

root.geometry("800x1000")

frame_header = Frame(root, bg="#b5daff", width=900, height=100, bd=5, relief=RIDGE)

frame_header.grid(row=0, column=1,pady=0, columnspan=5)
frame_header.grid_propagate(False)

frame_label = Label(frame_header,
                    text = "NCEA UNIMAP",
                    bg="#b5daff")
frame_label.grid(row=0, column=0, padx=0, pady=10)

titles = ["University Degrees", "NCEA Subjects", "NCEA Credits + Standards", "University of Melbourne Requirements"]
frame_header = Frame(root, bg="#b5daff", width=600, height=100, bd=5, relief=RIDGE)
frame_header.grid(row=0, column=0,sticky="ew", columnspan=5)
frame_header.grid_propagate(False)

frame_header.grid_columnconfigure(0, weight=1)
frame_header.grid_columnconfigure(1, weight=1)
frame_header.grid_columnconfigure(2, weight=1)


frame_menu = Frame(root, bg="#b5daff", width=600, height=100, bd=5, relief=RIDGE)
menu_lble = Label(root, text="Menu", font=("Helvetica 14 bold",28), fg = "black", bg="#b5daff")
menu_lble.grid(row=3, column=1, sticky="nw", padx=20)

button_width = 25
button_height = 2 

    
def switch_to_uom():
    for widget in root.winfo_children():
        widget.destroy()
        
    UomButtonpg.UoM_screen(root)
  
UoMDeg_button = Button(root, text= "Select UoM Subjects", width=button_width,
                    height=button_height, bg="white", fg="black", highlightbackground="white", command=switch_to_uom)
UoMDeg_button.grid(row=4, column=1, padx=20, pady=10)
def switch_to_ncea():
    for widget in root.winfo_children():
        widget.destroy()
        
    NCEAsub.NCEAsub_screen(root)

Ncea_button = Button(root, text= "Select Ncea subject", width=button_width,
                    height=button_height, bg="white", fg="black", highlightbackground="white", command=switch_to_ncea)
Ncea_button.grid(row=5, column=1, padx=20, pady=10) 

def switch_to_grades():
    for widget in root.winfo_children():
        widget.destroy()
        NCEAgrade.NCEAgrade_screen(root)

grades_button = Button(root, text= "Grades", width=button_width,
                    height=button_height, bg="white", fg="black", highlightbackground="white", command=switch_to_grades)
grades_button.grid(row=7, column=1, padx=20, pady=10)

def switch_to_elig():
    for widget in root.winfo_children():
        widget.destroy()
        Elig.elig_screen(root)

Elig_button = Button(root, text= "View Eligibility", width=button_width,
                    height=button_height, bg="white", fg="black", highlightbackground="white", command=switch_to_elig)
Elig_button.grid(row=6, column=1, padx=20, pady=10)




root.mainloop()
