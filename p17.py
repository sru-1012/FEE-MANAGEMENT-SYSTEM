'''
import sqlite3
from tkinter import *
def fdisplay():
    try:
        v=Tk()
        v.geometry("1000x800")
        con=sqlite3.connect("feemanagement.db")
        cur=con.cursor()
        query="select *from feedetails"
        cur.execute(query)
        records=cur.fetchall()
        total_rows=len(records)
        total_columns=len(records[0])
        for i in range(total_rows):
            for j in range(total_columns):
                e=Entry(v,font=("Arial",15),width=6)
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
def fdisplay():
    class PDF(FPDF):
        def header(self):
            self.set_font("Arial", "B", 12)
            self.cell(0, 10, "Fee details", 0, 1, 'C')
        def table_header(self, column_titles):
            self.set_font("Arial", "B", 12)
            self.cell(20, 10, column_titles[0], 1)
            self.cell(25, 10, column_titles[1], 1)
            self.cell(20, 10, column_titles[2], 1)
            self.cell(25, 10, column_titles[3], 1)
            self.cell(25, 10, column_titles[4], 1)
            self.cell(30, 10, column_titles[5], 1)
            self.cell(19, 10, column_titles[6], 1)
            self.cell(19, 10, column_titles[7], 1)
            self.ln()
        def table_row(self, row_data):
            self.set_font("Arial", "", 12)
            self.cell(20, 10, str(row_data[0]), 1)
            self.cell(25, 10, str(row_data[1]), 1)
            self.cell(20, 10, str(row_data[2]), 1)
            self.cell(25, 10, str(row_data[3]), 1)
            self.cell(25, 10, str(row_data[4]), 1)
            self.cell(30, 10, str(row_data[5]), 1)
            self.cell(19, 10, str(row_data[6]), 1)
            self.cell(19, 10, str(row_data[7]), 1)
            self.ln()
    def generate_pdf_report(data):
        pdf = PDF()
        pdf.add_page()

        # Add a header and title
        #pdf.header()
                    
        # Add table header
        column_titles = ["Rollno","Name","Course","Fixed fee","Extra fee","Total fee","Paid","Due"]
        pdf.table_header(column_titles)
                    
        # Add rows to the table
        for row in data:
            pdf.table_row(row)
            
        # Save the PDF to a file
        pdf.output("Fee_Details.pdf")
        file_path = 'E:/feesproject/Fee_details.pdf'
        file_path = os.path.abspath(file_path)
        if os.name == 'nt':  # For windows
            subprocess.run(['start', '', file_path], shell=True)
    try:
        con=sqlite3.connect("feemanagement.db")
        cur=con.cursor()
        query="select *from feedetails"
        cur.execute(query)
        data=cur.fetchall()
        generate_pdf_report(data)
    except sqlite3.Error as err:
        print(err)
    finally:
        con.close()
        


