import sqlite3
from tkinter import *
from tkinter import messagebox
from tkinter import Toplevel
from p3 import *
from p18 import *

def fun1(win,win7,name,password):
    nm=name.get()
    pw=password.get()
    try:
        con=sqlite3.connect("feemanagement.db")
        cur=con.cursor()
        query="select name,password from accountant"
        cur.execute(query)
        records=cur.fetchall()
        for row in records:
            if(row[0]==nm and row[1]==pw):
                res=messagebox.showinfo("login status","login successful")
                if res=="ok":
                    studetails(nm)
                    win7.destroy()
                    win.destroy()
                else:
                    messagebox.showinfo("login status","login fail and try again")
    except sqlite3.Error as err:
            print(err)
    finally:
            con.close()
       
def account(win):
    win7=Toplevel(win)
    win7.geometry("1000x800")
    name=StringVar()
    password=StringVar()
    Label(win7,text="Accountant login",font=("Arial",30)).place(x=350,y=100)
    Label(win7,text="Name:",font=("Arial",20)).place(x=200,y=200)
    Entry(win7,textvariable=name,font=("Arial",20)).place(x=350,y=200)    
    Label(win7,text="Password:",font=("Arial",20)).place(x=200,y=300)
    Entry(win7,show="*",textvariable=password,font=("Arial",20)).place(x=350,y=300)
    Button(win7,text="Login",font=("Arial",20),command=lambda: fun1(win,win7,name,password)).place(x=350,y=400)
    
