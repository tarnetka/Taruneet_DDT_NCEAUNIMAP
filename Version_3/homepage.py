
from tkinter import *
import tkinter as tk
import tkinter.ttk as ttk
from PIL import Image, ImageTk
import time 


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

titles = ["University Degrees", "NCEA Subjects", "N"]




    
def switch_to_uom():
    for widget in root.winfo_children():
        widget.destroy()
        
    UomButtonpg.UoM_screen(root)
  
UoMDeg_button = Button(root, text= "Select UoM Subjects", width=button_width,
                    height=button_height, bg="white", fg="black", highlightbackground="white", command=switch_to_uom)
UoMDeg_button.grid(row=4, column=1, padx=20, pady=10)