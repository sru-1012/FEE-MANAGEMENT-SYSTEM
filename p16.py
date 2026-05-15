import sqlite3
from tkinter import *
from tkinter import messagebox
def fclear():
    e.delete(0,END)    
    l1['text']=""
    l2['text']=""
    l3['text']=""
    l4['text']=""
    e1.delete(0,END)
   
def fupdate():
    try:
        con=sqlite3.connect("feemanagement.db")
        cur=con.cursor()
        r=e.get()
        p1=e1.get()
        tup=(int(p1)+paid,due,r)
        query="update feedetails set paid=?,due=? where rollno=?"
        cur.execute(query,tup)
        con.commit()
        res=messagebox.showinfo("update","Fee details updated")
        if res=="OK":
            e.delete(0,END)
            l1['text']=""
            l2['text']=""
            l3['text']=""
            l4['text']=""
            e1.delete(0,END)
            win14.destroy()
           
           
                
            
    except sqlite3.Error as err:
        print(err)
    finally:
        con.close()
def s1():
    res=""
    try:
        global p
        p=e1.get()            
        global due
        due=d-int(p)
        l4['text']=str(due)
        if(int(p)>tf):
            res=messagebox.showinfo("Error","Amount is more than required")
        if res=="ok":
            e1.delete(0,END)
            e1.insert(0,str(0))
    except ValueError:
        l4['text']=""
    win14.after(300,s1)
    Button(win14,text="Update",font=("Arial",20),command=fupdate).place(x=250,y=550)
    Button(win14,text="Clear",font=("Arial",20),command=fclear).place(x=500,y=550)
def gfeedet():
    global r
    r=int(e.get())
    try:
        con=sqlite3.connect("feemanagement.db")
        cur=con.cursor()
        tup=(r,)
        z=0
        query1="select rollno from feedetails"
        cur.execute(query1)
        rec=cur.fetchall()
        for res in rec:
            if(res[0]==r):
                z=1
                break
        if (z==0):
            messagebox.showinfo("Error","Invalid id")
        else:
            
            query="select name,course,totalfee,paid,due from feedetails where rollno=?"
            cur.execute(query,tup)
            con.commit()
            row=cur.fetchone()
            global n
            n=row[0]
            global c
            c=row[1]
            global tf
            tf=row[2]
            global paid
            paid=row[3]
            global d
            d=row[4]
            global l1
            l1=Label(win14,text=str(n),font=("Arial",20))
            l1.place(x=250,y=300)
            global l2
            l2=Label(win14,text=str(c),font=("Arial",20))
            l2.place(x=250,y=350)
            global l3
            l3=Label(win14,text=str(tf),font=("Arial",20))
            l3.place(x=250,y=400)
            global l4
            l4=Label(win14,text=str(d),font=("Arial",20))
            l4.place(x=250,y=500)
            e1.insert(0,str(0))
            s1()

    except sqlite3.Error as err:
        print(err)
    finally:
        con.close()
    
def edfee():
    global win14
    win14=Tk()
    win14.geometry("1000x800")
    Label(win14,text="Edit Fee",font=("Arial",20)).place(x=300,y=80)
    Label(win14,text="ID",font=("Arial",20)).place(x=80,y=150)
    global e
    e=Entry(win14,font=("Arial",20),width=8)
    e.place(x=80,y=200)
    e.delete(0,END)
    Button(win14,text="Search",font=("Arial",20),command=gfeedet).place(x=300,y=180)
   
    Label(win14,text="Name:",font=("Arial",20)).place(x=80,y=300)
    
    Label(win14,text="Course:",font=("Arial",20)).place(x=80,y=350)
    
    Label(win14,text="Total Fee:",font=("Arial",20)).place(x=80,y=400)
   
    
    Label(win14,text="Paid Fee:",font=("Arial",20)).place(x=80,y=450)
    global e1
    e1=Entry(win14,textvariable="paid",font=("Arial",20))
    e1.place(x=250,y=450)
    
    Label(win14,text="Due Fee:",font=("Arial",20)).place(x=80,y=500)


  

