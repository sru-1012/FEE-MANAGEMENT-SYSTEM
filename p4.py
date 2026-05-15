import sqlite3
from tkinter import *
from tkinter import messagebox
from p3 import *
def aclear():
    e1.delete(0,END)
    e2.delete(0,END)
    e3.delete(0,END)
    e4.delete(0,END)
def sample():
    s=e1.get()
    p=e2.get()
    e=e3.get()
    c=e4.get()
    try:
        con=sqlite3.connect("feemanagement.db")
        cur=con.cursor()
        query="insert into accountant(name,password,email,contactno)values(?,?,?,?)"
        tup=(s,p,e,c)
        cur.execute(query,tup)
        con.commit()
        res=messagebox.showinfo("message","Accountant added")
        if res=="ok":
            e1.delete(0,END)
            e2.delete(0,END)
            e3.delete(0,END)
            e4.delete(0,END)
            win3.destroy()
    except sqlite3.Error as err:
        print(err)
    finally:
        con.close()
def adddetails():
    global win3
    win3=Tk()
    win3.geometry("1000x800")
    
    global e1,e2,e3,e4
    Label(win3,text="Add Accountant",font=("Arial",30)).place(x=100,y=100)
    Label(win3,text="Name:",font=("Arial",20)).place(x=80,y=200)
    e1=Entry(win3,font=("Arial",20))
    e1.place(x=350,y=200)    
    Label(win3,text="Password:",font=("Arial",20)).place(x=80,y=300)
    e2=Entry(win3,font=("Arial",20))
    e2.place(x=350,y=300)
    Label(win3,text="Email:",font=("Arial",20)).place(x=80,y=400)
    e3=Entry(win3,font=("Arial",20))
    e3.place(x=350,y=400)
    Label(win3,text="Contact no:",font=("Arial",20)).place(x=80,y=500)
    e4=Entry(win3,font=("Arial",20))
    e4.place(x=350,y=500)
    e4.delete(0,END)
    Button(win3,text="Add Account",font=("Arial",20),command=sample).place(x=80,y=600)
    Button(win3,text="Clear",font=("Arial",20),command=aclear).place(x=350,y=600)
    

    

