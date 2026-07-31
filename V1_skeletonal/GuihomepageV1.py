#import Module 
from tkinter import *
import tkinter as tk
import tkinter.ttk as ttk
from PIL import Image, ImageTk
import time

root=tk.Tk()
#Title of the window
root.config(bg="white")
root.title("NCEA UNIMAP")
#Size of window 
root.geometry("800x1000")
#the frame for header
frame_header = Frame(root, bg="#b5daff", width=900, height=100, bd=5, relief=RIDGE)
frame_header.grid(row=0, column=1,pady=0, columnspan=5)
frame_header.grid_propagate(False)
#Text on top of frame
frame_label = Label(frame_header,
                    text="NCEA UNIMAP",
                    font = ("Helvetica 16 bold"),
                    bg="#b5daff")
frame_label.grid(row=0, column=0, padx=0, pady=10)






subjects = ["UoM Subjects", "Ncea Subjects", "UoM Courses", "Ncea Courses"]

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

"This is my log-in/logout button"
login_logout_button = tk.Button(
                    text="Login/Logout",
#fg is the text colour, bg is the background colour
                   bg="white", fg="black",
#highlightbackground is the colour of the border around the button
                   highlightbackground="white")
login_logout_button.grid(row=2, column=4, sticky="ne",padx=0)


frame_2 = Frame(root, bg="white")
frame_2.grid(row=2, column=0, pady=20, columnspan=2)

listbox= Listbox(frame_2, width=30, height=10)
listbox.grid(row=0, column=0, padx=10)

scrollbar = Scrollbar(frame_2, orient="vertical")
scrollbar.config(command=listbox.yview)

for subject in subjects:
    listbox.insert(END, subject)



menu_lble = Label(root, text="Menu", font=("Helvetica 14 bold",28), fg = "black", bg="#b5daff")
menu_lble.grid(row=3, column=1, sticky="nw", padx=20)


button_width = 25
button_height = 2 

def clear_window():
    clear_window()
    frame = tk.Frame(root)
    frame.grid(row=3, column=3, rowspan=5, sticky="nsew", padx=20, pady=10)
    label = tk.Label(frame, text="This is the new page")
    label.grid(row=0, column=0)
    btn = Button(root, text= "Select UoM Subjects", width=button_width,
                    height=button_height, bg="white", fg="black", highlightbackground="white")




Ncea_button = Button(root, text= "Select Ncea subject", width=button_width,
                    height=button_height, bg="white", fg="black", highlightbackground="white")
Ncea_button.grid(row=5, column=1, padx=20, pady=10)

Elig_button = Button(root, text= "View Eligibility", width=button_width,
                    height=button_height, bg="white", fg="black", highlightbackground="white")
Elig_button.grid(row=6, column=1, padx=20, pady=10)

progress_button = Button(root, text= "View Progress", width=button_width,
                    height=button_height, bg="white", fg="black", highlightbackground="white")
progress_button.grid(row=7, column=1, padx=20, pady=10)



divider = ttk.Separator(root, orient='vertical')
divider.grid(row=3, column=2, rowspan=5, sticky='ns', padx=50)

current_summarylbl = Label(root, text="Current Summary", font=("Helvetica 14 bold",28), fg = "black", bg="#b5daff")
current_summarylbl.grid(row=3, column=3, sticky="nw", padx=20)

selected_courselble = Label(root, text="Selected Course:", font=("Helvetica 14 bold",15), fg = "black",bg="white")
selected_courselble.grid(row=4, column=3, padx=0)

currentrank_lble = Label(root, text="Current Rank Score:", font=("Helvetica 14 bold",15), fg = "black",bg="white")
currentrank_lble.grid(row=5, column=3, padx=0)

reqrankscore_lble = Label(root, text="Required Rank Score:", font=("Helvetica 14 bold",15), fg = "black",bg="white")
reqrankscore_lble.grid(row=6, column=3, padx=0)

eligibility_lble = Label(root, text="Eligibility:", font=("Helvetica 14 bold",15), fg = "black",bg="white")
eligibility_lble.grid(row=7, column=3, padx=0)

#progress bar 
progress = ttk.Progressbar(root, orient=HORIZONTAL, length=200, mode='determinate', maximum= 320)

def bar():
    for value in (20, 40, 50, 60, 80, 100):
        progress['value'] = value
        root.update_idletasks()

progress.grid(row=8, column=3, pady=20)

Button(root, text='Start', command=bar).grid(row=9, column=3)




root.mainloop()








