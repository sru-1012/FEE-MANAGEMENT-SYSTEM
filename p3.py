
from tkinter import *
from p4 import *
from p5 import *
from p6 import *
from p7 import *
def f2():
    win2=Tk()
    win2.geometry("1000x800")
    Label(win2,text=" Admin Section",font=("Arial",30)).place(x=330,y=100)
    Button(win2,text="Add Accountant",font=("Arial",20),width=25,command=adddetails).place(x=240,y=200)
    Button(win2,text="View Accountant",font=("Arial",20),width=25,command=display).place(x=240,y=300)
    Button(win2,text="Edit Accountant",font=("Arial",20),width=25,command=editdetails).place(x=240,y=400)
    Button(win2,text="Delete Accountant",font=("Arial",20),width=25,command=pro).place(x=240,y=500)
    
