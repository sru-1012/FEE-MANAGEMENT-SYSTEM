import sqlite3
from tkinter import *
from tkinter import messagebox
def stu():
    global win9
    win9=Tk()
    win9.geometry("1000x800")
    global e1,e2,e3,t,e5,e6,e7,e8
    
    Label(win9,text="Add student",font=("Arial",30)).place(x=200,y=30)
    Label(win9,text="Name:",font=("Arial",20)).place(x=80,y=100)
    e1=Entry(win9,font=("Arial",20))
    e1.place(x=350,y=100)    
    Label(win9,text="Email:",font=("Arial",20)).place(x=80,y=150)
    e2=Entry(win9,font=("Arial",20))
    e2.place(x=350,y=150)
    Label(win9,text="Course:",font=("Arial",20)).place(x=80,y=200)
    e3=Entry(win9,font=("Arial",20))
    e3.place(x=350,y=200)
    Label(win9,text="Address:",font=("Arial",20)).place(x=80,y=250)
    t=Text(win9,font=("Arial",20),width=20,height=2)
    t.place(x=350,y=250)
    Label(win9,text="City:",font=("Arial",20)).place(x=80,y=350)
    e5=Entry(win9,font=("Arial",20))
    e5.place(x=350,y=350)
    Label(win9,text="State:",font=("Arial",20)).place(x=80,y=400)
    e6=Entry(win9,font=("Arial",20))
    e6.place(x=350,y=400)
    Label(win9,text="Country:",font=("Arial",20)).place(x=80,y=450)
    e7=Entry(win9,font=("Arial",20))
    e7.place(x=350,y=450)
    Label(win9,text="Contact no:",font=("Arial",20)).place(x=80,y=500)
    e8=Entry(win9,font=("Arial",20))
    e8.place(x=350,y=500)
    e8.delete(0,END)
    Button(win9,text="Add student",font=("Arial",20),command=stsample).place(x=150,y=580)
    Button(win9,text="Clear",font=("Arial",20),command=adclear).place(x=400,y=580)    
    
def stsample():
    s=e1.get()
    e=e2.get()
    cu=e3.get()
    a=t.get("1.0",END)
    ci=e5.get()
    st=e6.get()
    cou=e7.get()
    c=e8.get()
    try:
        con=sqlite3.connect("feemanagement.db")
        cur=con.cursor()
        query1="insert into student(name,email,course,address,city,state,country,contact)values(?,?,?,?,?,?,?,?)"
        tup1=(s,e,cu,a,ci,st,cou,c)
        cur.execute(query1,tup1)
        query2="insert into feedetails(name,course,fixedfee,extrafee,totalfee,paid,due)values(?,?,?,?,?,?,?)"
        tup2=(s,cu,0,0,0,0,0)
        cur.execute(query2,tup2)
        
        con.commit()
        res=messagebox.showinfo("message","Student added")
        if res=="ok":
            e1.delete(0,END)
            e2.delete(0,END)
            e3.delete(0,END)
            e5.delete(0,END)
            e6.delete(0,END)
            e7.delete(0,END)
            e8.delete(0,END)
            t.delete("1.0",END)
            win9.destroy()
           
    except sqlite3.Error as err:
        print(err)
    finally:
        con.close()

def adclear():
     e1.delete(0,END)
     e2.delete(0,END)
     e3.delete(0,END)
     e5.delete(0,END)
     e6.delete(0,END)
     e7.delete(0,END)
     e8.delete(0,END)
     t.delete("1.0",END)
           


      
