'''
import sqlite3
from tkinter import *
def display():
    try:
        T=Tk()
        T.geometry("1000x800")
        con=sqlite3.connect("feemanagement.db")
        cur=con.cursor()
        query="select *from accountant"
        cur.execute(query)
        records=cur.fetchall()
        total_rows=len(records)
        total_columns=len(records[0])
        for i in range(total_rows):
            for j in range(total_columns):
                e=Entry(T,font=("Arial",15))
                e.grid(row=i,column=j)
                e.insert(END,records[i][j])
       
    except sqlite3.Error as err:
        print(err)
    finally:
        con.close()

'''
from fpdf import FPDF
import sqlite3
import subprocess
import os
def display():
    class PDF(FPDF):
        def header(self):
            self.set_font("Arial", "B", 12)
            self.cell(0, 10, "Accountant details", 0, 1, 'C')
        def table_header(self, column_titles):
            self.set_font("Arial", "B", 12)
            self.cell(10, 10, column_titles[0], 1)
            self.cell(30, 10, column_titles[1], 1)
            self.cell(30, 10, column_titles[2], 1)
            self.cell(50, 10, column_titles[3], 1)
            self.cell(60, 10, column_titles[4], 1)
            self.ln()
        def table_row(self, row_data):
            self.set_font("Arial", "", 12)
            self.cell(10, 10, str(row_data[0]), 1)
            self.cell(30, 10, str(row_data[1]), 1)
            self.cell(30, 10, str(row_data[2]), 1)
            self.cell(50, 10, str(row_data[3]), 1)
            self.cell(60, 10, str(row_data[4]), 1)
            self.ln()
    def generate_pdf_report(data):
        pdf = PDF()
        pdf.add_page()

        # Add a header and title
        #pdf.header()
                    
        # Add table header
        column_titles = ["id", "Name", "Password", "Email", "contactno"]
        pdf.table_header(column_titles)
                    
        # Add rows to the table
        for row in data:
            pdf.table_row(row)
            
        # Save the PDF to a file
        pdf.output("Accountant_Details.pdf")
        file_path = 'E:/feesproject/Accountant_details.pdf'
        file_path = os.path.abspath(file_path)
        if os.name == 'nt':  # For windows
            subprocess.run(['start', '', file_path], shell=True)
    try:
        con=sqlite3.connect("feemanagement.db")
        cur=con.cursor()
        query="select *from accountant"
        cur.execute(query)
        data=cur.fetchall()
        generate_pdf_report(data)
    except sqlite3.Error as err:
        print(err)
    finally:
        con.close()
        

