import sqlite3
from tkinter import *
from tkinter import messagebox
def sdelete():
    global win11
    win11=Tk()
    win11.geometry("1000x800")

    global e1

    Label(win11,text="Delete student",font=("Arial",30)).place(x=100,y=100)
    Label(win11,text="Rollno",font=("Arial",20)).place(x=80,y=200)
    e1=Entry(win11,font=("Arial",20))
    e1.place(x=80,y=240)
    e1.delete(0,END)
    Button(win11,text="Delete",font=("Arial",20),command=sdel).place(x=500,y=230)
def sdel():
    try:
        global r
        r=int(e1.get())
        con=sqlite3.connect("feemanagement.db")
        cur=con.cursor()
        tup=(r,)
        z=0
        query1="select rollno from student"
        cur.execute(query1)
        rec=cur.fetchall()
        for res in rec:
            if(res[0]==r):
                z=1
                break
        if(z==0):
            messagebox.showinfo("Error","Invalid id")
        else: 
            query1="delete from student where rollno=?"
            cur.execute(query1,tup)
            query2="delete from feedetails where rollno=?"
            cur.execute(query2,tup)
            con.commit()
            res=messagebox.showinfo("delete","Student deleted")
            if res=="ok":
                e1.delete(0,END)
                win11.destroy()
    except sqlite3.Error as err:
        print(err)
    finally:
            con.close()

