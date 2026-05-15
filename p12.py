import sqlite3
from tkinter import *
from tkinter import messagebox

def supdate():
    try:
        con=sqlite3.connect("feemanagement.db")
        cur=con.cursor()
        s=e2.get()
        e=e3.get()
        cu=e4.get()
        a=t.get("1.0",END)
        ci=e5.get()
        st=e6.get()
        cou=e7.get()
        c=e8.get()
        
        tup=(s,e,cu,a,ci,st,cou,c,r)
        query="update student set name=?,email=?,course=?,address=?,city=?,state=?,country=?,contact=? where rollno=?"
        cur.execute(query,tup)
        con.commit()
        res=messagebox.showinfo("update","Student updated ")
        if res=="ok":
            e1.delete(0,END)
            e2.delete(0,END)
            e3.delete(0,END)
            e4.delete(0,END)
            e5.delete(0,END)
            e6.delete(0,END)
            e7.delete(0,END)
            e8.delete(0,END)
            t.delete("1.0",END)
            win10.destroy()
            
    except sqlite3.Error as err:
        print(err)
    finally:
        con.close()
def stsearch():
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
            query="select *from student where rollno=?"
            cur.execute(query,tup)
            row=cur.fetchone()
            e2.insert(0,str(row[1]))
            e3.insert(0,str(row[2]))
            e4.insert(0,str(row[3]))
            t.insert("1.0",str(row[4]))
            e5.insert(0,str(row[5]))
            e6.insert(0,str(row[6]))
            e7.insert(0,str(row[7]))
            e8.insert(0,str(row[8]))
            
            Button(win10,text="update ",font=("Arial",20),command=supdate).place(x=300,y=600)
            Button(win10,text="Clear",font=("Arial",20),command=stclear).place(x=500,y=600)

    except sqlite3.Error as err:
        print(err)
    finally:
        con.close()
def seditdetails():
    global win10
    win10=Tk()
    win10.geometry("1000x800")

    global e1,e2,e3,t,e4,e5,e6,e7,e8
    Label(win10,text="Edit student",font=("Arial",30)).place(x=200,y=30)
    Label(win10,text="Rollno",font=("Arial",20)).place(x=80,y=100)
    e1=Entry(win10,font=("Arial",20))
    e1.place(x=250,y=100)
    e1.delete(0,END)
    Button(win10,text="Load record",font=("Arial",20),command=stsearch).place(x=600,y=90)
    Label(win10,text="Name:",font=("Arial",20)).place(x=80,y=150)   
    e2=Entry(win10,font=("Arial",20))
    e2.place(x=250,y=150)
    Label(win10,text="Email:",font=("Arial",20)).place(x=80,y=200)
    e3=Entry(win10,font=("Arial",20))
    e3.place(x=250,y=200)
    Label(win10,text="Course:",font=("Arial",20)).place(x=80,y=250)
    e4=Entry(win10,font=("Arial",20))
    e4.place(x=250,y=250)
    Label(win10,text="Address:",font=("Arial",20)).place(x=80,y=300)
    t=Text(win10,font=("Arial",20),width=20,height=2)
    t.place(x=250,y=300)
    Label(win10,text="City:",font=("Arial",20)).place(x=80,y=400)
    e5=Entry(win10,font=("Arial",20))
    e5.place(x=250,y=400)
    Label(win10,text="State:",font=("Arial",20)).place(x=80,y=450)
    e6=Entry(win10,font=("Arial",20))
    e6.place(x=250,y=450)
    Label(win10,text="Country:",font=("Arial",20)).place(x=80,y=500)
    e7=Entry(win10,font=("Arial",20))
    e7.place(x=250,y=500)
    Label(win10,text="Contact no:",font=("Arial",20)).place(x=80,y=550)
    e8=Entry(win10,font=("Arial",20))
    e8.place(x=250,y=550)
    e8.delete(0,END)

def stclear():
    e1.delete(0,END)
    e2.delete(0,END)
    e3.delete(0,END)
    e4.delete(0,END)
    e5.delete(0,END)
    e6.delete(0,END)
    e7.delete(0,END)
    e8.delete(0,END)
    t.delete("1.0",END)



