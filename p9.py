
from tkinter import *
from p10 import *
from p11 import *
from p12 import *
from p13 import *
def fun2():
    win8=Tk()
    win8.geometry("1000x800")
    Label(win8,text=" Accountant Section",font=("Arial",30)).place(x=250,y=100)
    Button(win8,text="Add student",font=("Arial",20),width=25,command=stu).place(x=200,y=170)
    Button(win8,text="View student",font=("Arial",20),width=25,command=stdisplay).place(x=200,y=250)
    Button(win8,text="Edit student",font=("Arial",20),width=25,command=seditdetails).place(x=200,y=330)
    Button(win8,text="Delete student",font=("Arial",20),width=25,command=sdelete).place(x=200,y=400)
    


