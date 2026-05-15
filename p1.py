
from tkinter import *
import p2
import p8

win=Tk()
win.geometry("1000x800")
Label(win,text="Login Section",font=("Arial",30)).place(x=400,y=150)
Button(win,text="Admin login",font=("Arial",20),width=25,command=lambda: p2.alog(win)).place(x=300,y=250)
Button(win,text="Accountant login",font=("Arial",20),width=25,command=lambda: p8.account(win)).place(x=300,y=350)


