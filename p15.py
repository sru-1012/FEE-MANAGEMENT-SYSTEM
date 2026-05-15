from tkinter import *
import sqlite3
from tkinter import messagebox
def gfee():
    global r
    r=int(e1.get())
    try:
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
            query="select name,course from student where rollno=?"
            cur.execute(query,tup)
            row=cur.fetchone()
            global n
            n=row[0]
            global c
            c=row[1]
            l1=Label(win13,text=str(n),font=("Arial",20))
            l1.place(x=300,y=300)
            l2=Label(win13,text=str(c),font=("Arial",20))
            l2.place(x=300,y=400)
    except sqlite3.Error as err:
        print(err)
    finally:
        con.close()       
def adfee():
    global win13
    win13=Tk()
    win13.geometry("1000x800")
    Label(win13,text="Fee details",font=("Arial",30)).place(x=300,y=80)
    
    Label(win13,text="ID",font=("Arial",20)).place(x=80,y=150)
    global e1
    e1=Entry(win13,font=("Arial",20),width=8)
    e1.place(x=80,y=200)
    e1.delete(0,END)
    b=Button(win13,text="Search",font=("Arial",20),command=gfee)
    b.place(x=300,y=180)
    
    Label(win13,text="Name:",font=("Arial",20)).place(x=80,y=300)

    Label(win13,text="Course:",font=("Arial",20)).place(x=80,y=400)
    
    
    Label(win13,text="Fee fixed:",font=("Arial",20)).place(x=80,y=500)
    global e2
    e2=Entry(win13,font=("Arial",20))
    e2.place(x=250,y=500)
    
    Label(win13,text="Extra fee:",font=("Arial",20)).place(x=80,y=600)
    global e3
    e3=Entry(win13,font=("Arial",20))
    e3.place(x=250,y=600)
    Button(win13,text="OK",font=("Arial",20),width=10,command=infee).place(x=350,y=700)
    
def infee():
    ff=int(e2.get())
    ef=int(e3.get())
    tf=ff+ef
    try:
        con=sqlite3.connect("feemanagement.db")
        cur=con.cursor()
        query="update feedetails set fixedfee=?,extrafee=?,totalfee=?,paid=?,due=? where rollno=?"
        tup=(ff,ef,tf,0,tf,r)
        cur.execute(query,tup)
        con.commit()
        res=messagebox.showinfo("message","Fee details Added")
        if res=="ok":
            e1.delete(0,END)
            e2.delete(0,END)
            e3.delete(0,END)
            win13.destroy()

    except sqlite3.Error as err:
        print(err)
    finally:
        con.close()
        
        
 
  
