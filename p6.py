import sqlite3
from tkinter import *
from tkinter import messagebox
def bclear():
    e1.delete(0,END)
    e2.delete(0,END)
    e3.delete(0,END)
    e4.delete(0,END)
    e5.delete(0,END)

def update():
   
    try:
        con=sqlite3.connect("feemanagement.db")
        cur=con.cursor()
      
        s=e2.get()
        p=e3.get()
        e=e4.get()
        c=e5.get()
        tup=(s,p,e,c,i)
        query="update accountant set name=?,password=?,email=?,contactno=? where aid=?"
        cur.execute(query,tup)
        con.commit()
       
            
        res=messagebox.showinfo("update","Accountant updated")
        if res=="ok":
            e1.delete(0,END)
            e2.delete(0,END)
            e3.delete(0,END)
            e4.delete(0,END)
            e5.delete(0,END)
            win4.destroy()
            
    except sqlite3.Error as err:
        print(err)
    finally:
        con.close()
def search():
    
    global i
    i=int(e1.get())
    
    try:
        con=sqlite3.connect("feemanagement.db")
        cur=con.cursor()
        tup=(i,)
        z=0
        query1="select aid from accountant"
        cur.execute(query1)
        rec=cur.fetchall()
        for res in rec:
            if(res[0]==i):
                z=1
                break
        if(z==0):
            messagebox.showinfo("Error","invalid id")
        else:
            query="select *from accountant where aid=?"
            cur.execute(query,tup)
            row=cur.fetchone()
            e2.insert(0,str(row[1]))
            e3.insert(0,str(row[2]))
            e4.insert(0,str(row[3]))
            e5.insert(0,str(row[4]))
            Button(win4,text="update",font=("Arial",20),command=update).place(x=300,y=600)
            Button(win4,text="clear",font=("Arial",20),command=bclear).place(x=450,y=600)

    except sqlite3.Error as err:
        print(err)
    finally:
        con.close()
def editdetails():
    global win4
    win4=Tk()
    win4.geometry("1000x800")
    
    global e1,e2,e3,e4,e5
    Label(win4,text="Edit Accountant",font=("Arial",30)).place(x=100,y=100)
    Label(win4,text="aid",font=("Arial",20)).place(x=80,y=200)
    e1=Entry(win4,font=("Arial",20))
    e1.place(x=80,y=240)
    e1.delete(0,END)
    Button(win4,text="search",font=("Arial",20),command=search).place(x=500,y=230)
    Label(win4,text="Name:",font=("Arial",20)).place(x=80,y=350)   
    e2=Entry(win4,font=("Arial",20))
    e2.place(x=300,y=350)
    Label(win4,text="password:",font=("Arial",20)).place(x=80,y=400)
    e3=Entry(win4,show="*",font=("Arial",20))
    e3.place(x=300,y=400)
    Label(win4,text="Email:",font=("Arial",20)).place(x=80,y=450)
    e4=Entry(win4,font=("Arial",20))
    e4.place(x=300,y=450)
    Label(win4,text="contact no:",font=("Arial",20)).place(x=80,y=500)
    e5=Entry(win4,font=("Arial",20))
    e5.place(x=300,y=500)
    e5.delete(0,END)


