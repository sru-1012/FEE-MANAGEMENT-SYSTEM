from tkinter import *
from p15 import *
from p16 import *
from p17 import *
def ferepo():
    win12=Tk()
    win12.geometry("1000x800")
    Label(win12,text=" Fee Report",font=("Arial",30)).place(x=300,y=100)
    Button(win12,text="Add Fee",font=("Arial",20),width=25,command=adfee).place(x=200,y=250)
    Button(win12,text="View Fee",font=("Arial",20),width=25,command=fdisplay).place(x=200,y=350)
    Button(win12,text="Edit Fee",font=("Arial",20),width=25,command=edfee).place(x=200,y=450)
   

