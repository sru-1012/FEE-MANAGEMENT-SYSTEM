import sqlite3
from tkinter import *
from tkinter import messagebox
def pro():
    global win6
    win6=Tk()
    win6.geometry("1000x800")

    global e1

    Label(win6,text="Delete Accountant",font=("Arial",30)).place(x=100,y=100)
    Label(win6,text="aid",font=("Arial",20)).place(x=80,y=200)
    e1=Entry(win6,font=("Arial",20))
    e1.place(x=80,y=240)
    e1.delete(0,END)
    Button(win6,text="Delete",font=("Arial",20),command=adelete).place(x=500,y=230)
def adelete():
        try:
            global i
            i=int(e1.get())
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
                messagebox.showinfo("Error","Invalid id")
            else:
                query="delete from accountant where aid=?"
                cur.execute(query,tup)
                con.commit()
                res=messagebox.showinfo("delete","Accountant deleted")
                if res=="ok":
                    e1.delete(0,END)
                    win6.destroy()
        except sqlite3.Error as err:
            print(err)
        finally:
            con.close()

