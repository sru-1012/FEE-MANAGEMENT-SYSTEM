from tkinter import *
from p9 import *
from p14 import *
from p17 import *
from p21 import *
def  studetails(name):
    win12=Tk()
    win12.geometry("1000x800")
    Label(win12,text=" View details",font=("Arial",30)).place(x=300,y=100)
    Button(win12,text="My details",font=("Arial",20),width=25,command=lambda: asearch(name)).place(x=250,y=200)
    Button(win12,text="Student details",font=("Arial",20),width=25,command=fun2).place(x=250,y=300)
    Button(win12,text="Student fee details",font=("Arial",20),width=25,command=ferepo).place(x=250,y=400)
       

