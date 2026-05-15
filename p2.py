import sqlite3
from tkinter import *
from tkinter import messagebox
from tkinter import Toplevel
from p3 import *
from p19 import *


def f1(win,win1,username,password):
    name=username.get()
    pas=password.get()
    try:
        con=sqlite3.connect("feemanagement.db")
        cur=con.cursor()
        query="select * from alogin"
        cur.execute(query)
        row=cur.fetchone()
        u=row[0]
        p=row[1]
    except sqlite3.Error as err:
        print(err)
    finally:
        con.close()

    if name==u and pas==p:
        res=messagebox.showinfo("login status","login successful")
        if res=="ok":
            adsection()
            win1.destroy()
            win.destroy()
        
        
    else:
        messagebox.showinfo("login status","login fail and try again")


       
def alog(win):
    
    win1=Toplevel(win)
    win1.geometry("1000x800")
    username=StringVar()
    password=StringVar()
    Label(win1,text="Admin login",font=("Arial",30)).place(x=350,y=100)
    Label(win1,text="Name:",font=("Arial",20)).place(x=200,y=200)
    Entry(win1,textvariable=username,font=("Arial",20)).place(x=350,y=200)    
    Label(win1,text="Password:",font=("Arial",20)).place(x=200,y=300)
    Entry(win1,show="*",textvariable=password,font=("Arial",20)).place(x=350,y=300)
    Button(win1,text="Login",font=("Arial",20),command=lambda: f1(win,win1,username,password)).place(x=400,y=400)
    

