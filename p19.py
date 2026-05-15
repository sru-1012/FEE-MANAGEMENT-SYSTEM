from tkinter import *
from p3 import *
from p20 import *
def adsection():
    win17=Tk()
    win17.geometry("1000x800")
    Label(win17,text="Admin section ",font=("Arial",30)).place(x=370,y=200)
    Button(win17,text="Accountant details",font=("Arial",20),width=25,command=f2).place(x=280,y=280)
    Button(win17,text="Student details",font=("Arial",20),width=25,command=stsection).place(x=280,y=360)




    
