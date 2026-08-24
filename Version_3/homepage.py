
from tkinter import *
import tkinter as Tk
import tkinter.ttk as ttk
from PIL import Image, ImageTk
import time 
import UomButtonpgV3
import NceasubjectsV3 
import Elig
import login


"""This is the header of my page"""
def Home_screen(root, username):
      #makes sure that there is nothing on the page
      for widget in root.winfo_children():
            widget.destroy()
            
      root.config(bg="white")
      root.title("NCEA UNIMAP")
      root.geometry("500x750")
      #creating thr frame and the adding in the title 
      frame_header = Frame(root, bg="#b5daff", height=100, bd=3, relief=RIDGE, width=500)
      frame_header.grid(row=0,column=0, columnspan=2, sticky="ew")
      frame_header.grid_propagate(False)
      
      img = Image.open("logo.png").resize((60,60))
      _logo_image = ImageTk.PhotoImage(img)
      Tk.Label(frame_header, image=_logo_image).grid(row=0,column=1,)
      
      
      
      
      
      
      frame_label = Label(frame_header,
                    text = "NCEA UNIMAP",
                    bg="#b5daff", font=("Helvetica bold",26),fg="white")
      frame_label.grid(row=0, column=2,columnspan=2, padx=5, pady=20)
      frame_header.grid_columnconfigure(0,weight=1)
      frame_header.grid_columnconfigure(3,weight=1)
      
      #the welcome message 
      welcome = Label(root, text="Welcome to NCEA UNIMAP!", bg="White",
                         fg="black", font=("helvetica",26,"bold"))
      welcome.grid(row=1,column=0,columnspan=2,pady=10, padx=5,)
      
      #the description of what the app is about 
      description = Label(root, 
text=("""Explore university degrees avaliable at the University of Melbourne,\n
      Chose your NCEA Subject,\n
      View Standards and Add your Credits, check your eligibility!"""),
      bg="white", fg ="Black", font=("Helvetica",11,"bold"))
      description.grid(row=2,column=0, columnspan=2,pady=10,padx=5, sticky="w" )

      
      menu_title = Tk.Label(root, text="What would you like to explore", 
                            bg="white", fg="black", font=("helvetica",15,"bold"))
      menu_title.grid(row=4,column=0,columnspan=2, pady=10)

      button_height = 3
      button_width = 25
      
      
      def switch_to_uom():
            for widget in root.winfo_children():
                  widget.destroy()
            UomButtonpgV3.UoM_screen(root,username)
      
      def switch_to_ncea():
            for widget in root.winfo_children():
                  widget.destroy()
            NceasubjectsV3.NCEAsub_screen(root,username)
            
            
      def switch_to_elig():
            for widget in root.winfo_children():
                  widget.destroy()
            Elig.elig_screen(root, username)
            
      def logout():
            login.login_screen(root)
          
           
      UoMDeg_button = Button(root, text= "University Degrees", width=button_width,
height=button_height, bg="white", fg="black", highlightbackground="white", command=switch_to_uom,font=("Helvetica",15,"bold"))
      UoMDeg_button.grid(row=6, column=0, padx=50, pady=8)
                  
      Ncea_button = Button(root, text= "Select Ncea subject", width=button_width,
height=button_height, bg="white", fg="black", highlightbackground="white", command=switch_to_ncea,font=("Helvetica",15,"bold"))
      Ncea_button.grid(row=7, column=0, padx=50, pady=8) 
                 
      Elig_button = Button(root, text= "View Eligibility", width=button_width,
height=button_height, bg="white", fg="black", highlightbackground="white", command=switch_to_elig,font=("Helvetica",15,"bold"))
      Elig_button.grid(row=8, column=0, padx=50, pady=8)
      
      logout_button = Button(root, text="Logout", width=button_width,
height=button_height, bg="white", fg="black", highlightbackground="white", command=logout,font=("Helvetica",15,"bold"))
      logout_button.grid(row=9, column=0, padx=50, pady=8)


      
      
      
      
      
    
    
    
    
    
    
    

