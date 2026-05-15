from tkinter import *
from p11 import *
from p17 import *
def  stsection():
    win16=Tk()
    win16.geometry("1000x800")
    Label(win16,text=" Student section",font=("Arial",30)).place(x=330,y=180)
    Button(win16,text="Student Info",font=("Arial",20),width=25,command=stdisplay).place(x=250,y=250)
    Button(win16,text=" View Student Fee",font=("Arial",20),width=25,command=fdisplay).place(x=250,y=330)
    
      

