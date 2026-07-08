import pymysql
from tkinter import Menu, messagebox

conn = pymysql.connect(host='localhost', database='bankdb', user='root', password='xerneas31')
                cur = conn.cursor()
                
                cur.execute("SELECT AccNumber,BankName FROM UserAccounts WHERE UserName='Jashan_100' ")
                data = cur.fetchone()
                
                if data:
                    acc_no = data[0]
                    b_name = data[1]
                else:
                    tk.messagebox.showerror("Error", "No account found for this user!")
                    return