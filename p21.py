from tkinter import *
import sqlite3
def asearch(name):
    global win17
    win17=Tk()
    win17.geometry("1000x800")
    Label(win17,text="Accountant details",font=("Arial",30)).place(x=100,y=100)
    Label(win17,text="ID:",font=("Arial",20)).place(x=80,y=200)
    Label(win17,text="Name:",font=("Arial",20)).place(x=80,y=250)
    Label(win17,text="Password:",font=("Arial",20)).place(x=80,y=300)
    Label(win17,text="Email:",font=("Arial",20)).place(x=80,y=350)
    Label(win17,text="CONTACT no:",font=("Arial",20)).place(x=80,y=400)
    try:
        con=sqlite3.connect("feemanagement.db")
        cur=con.cursor()
        tup=(name,)
        query="select *from accountant where name=?"
        cur.execute(query,tup)
        row=cur.fetchone()
        r=row[0]
        n=row[1]
        p=row[2]
        e=row[3]
        co=row[4]
        l1=Label(win17,text=str(r),font=("Arial",20))
        l1.place(x=300,y=200)

        l2=Label(win17,text=str(n),font=("Arial",20))
        l2.place(x=300,y=250)

        l3=Label(win17,text=str(p),font=("Arial",20))
        l3.place(x=300,y=300)
        
        l4=Label(win17,text=str(e),font=("Arial",20))
        l4.place(x=300,y=350)
        
        l5=Label(win17,text=str(co),font=("Arial",20))
        l5.place(x=300,y=400)
    except sqlite3.Error as err:
        print(err)
    finally:
        con.close()
            

            
            



