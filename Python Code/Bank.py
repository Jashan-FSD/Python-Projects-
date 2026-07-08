import tkinter as tk
from tkinter import messagebox
import pymysql

class Bank():
    
    def __init__(self,root):
        
        self.root = root
        self.root.title("Bank Management")
        
        scrn_width = self.root.winfo_screenwidth()
        scrn_height = self.root.winfo_screenheight()
        
        self.root.geometry(f"{scrn_width}x{scrn_height}+0+0")
        
        mainLable = tk.Label(self.root, text="Bank Account Management System", 
                             font=("Arial",40,"bold"), bg="light green", bd=5, relief="groove")
        mainLable.pack(side="top", fill="x")
        
        mainFrame = tk.Frame(self.root, bg="light gray", bd=5, relief="groove")
        mainFrame.place(x=550, y=120, width=450, height=500)
        
        openAcBtn = tk.Button(mainFrame, width=20, text="Open Account", bg="light blue", bd=3, 
                              relief="raised", font=("Arial",20,"bold"), command=self.openAcc)
        openAcBtn.grid(row=0, column=0, padx=40, pady=50)
        
        depBtn = tk.Button(mainFrame, width=20, text="Deposit", bg="light blue", bd=3, 
                              relief="raised", font=("Arial",20,"bold"), command=self.deposit)
        depBtn.grid(row=1, column=0, padx=40, pady=50)
        
        wdBtn = tk.Button(mainFrame, width=20, text="Withdraw", bg="light blue", bd=3, 
                              relief="raised", font=("Arial",20,"bold"), command=self.withdraw)
        wdBtn.grid(row=2, column=0, padx=40, pady=50)
    
    def openAcc(self):
        self.openAccFrame = tk.Frame(self.root, bg="light gray", bd=5, relief="ridge")
        self.openAccFrame.place(x=550, y=120, width=450, height=500)
        
        user_name_label = tk.Label(self.openAccFrame, text="User Name :", bg="light gray", 
                                   font=("Arial",15,"bold"))
        user_name_label.grid(row=0, column=0, padx=20, pady=30)
        self.user_name_entry = tk.Entry(self.openAccFrame, width=15, font=("Arial",15))
        self.user_name_entry.grid(row=0, column=1, padx=5, pady=30)
        
        user_password_label = tk.Label(self.openAccFrame, text="Password :", bg="light gray", 
                                  font=("Arial",15,"bold"))
        user_password_label.grid(row=1, column=0, padx=20, pady=30)
        self.user_password_entry = tk.Entry(self.openAccFrame, width=15, font=("Arial",15))
        self.user_password_entry.grid(row=1, column=1, padx=5, pady=30)
        
        confirm_password_label = tk.Label(self.openAccFrame, text="Confirm Pasword :", 
                                          bg="light gray", font=("Arial",15,"bold"))
        confirm_password_label.grid(row=2, column=0, padx=20, pady=30)
        self.confirm_password_entry = tk.Entry(self.openAccFrame, width=15, font=("Arial",15))
        self.confirm_password_entry.grid(row=2, column=1, padx=5, pady=30)
        
        confirm = tk.Button(self.openAccFrame, text="Confirm", bg="light blue", bd=3, 
                          width=10, relief="raised", font=("Arial",15), command=self.insert_values)
        confirm.grid(row=3, column=0, padx=40, pady=120)
        
        closeBtn = tk.Button(self.openAccFrame, text="Close", bg="light blue", bd=3, 
                             width=10, relief="raised", font=("Arial",15), command=self.close_openAcc)
        closeBtn.grid(row=3, column=1, padx=40, pady=120)
        
    def close_openAcc(self):
        self.openAccFrame.destroy()
    
    def insert_values(self):
        uName = self.user_name_entry.get()
        uPwd = self.user_password_entry.get()
        cPwd = self.confirm_password_entry.get()
        
        if uPwd == cPwd:
            conn = pymysql.connect(host='localhost', database='bankdb', user='root', password='xerneas31')
            cur = conn.cursor()
            cur.execute("INSERT INTO account (userName, userPw) VALUES(%s, %s)",(uName, uPwd))
            conn.commit()
            conn.close()
            tk.messagebox.showinfo("Success", "Account Opened Successfuly!")
            self.clear_values()
        else:
            tk.messagebox.showerror("Error", "Both Passwords Should Be Same!")
            self.clear_values()
        
    def clear_values(self):
        self.user_name_entry.delete(0,tk.END)
        self.password_entry.delete(0,tk.END)
        self.confirm_password_entry.delete(0,tk.END)
        
    def deposit(self):
        self.depFrame = tk.Frame(self.root, bg="light gray", bd=5, relief="ridge")
        self.depFrame.place(x=550, y=120, width=450, height=500)
        
        dep_name_label = tk.Label(self.depFrame, text="User Name :", bg="light gray", 
                                   font=("Arial",15,"bold"))
        dep_name_label.grid(row=0, column=0, padx=20, pady=30)
        self.dep_name_entry = tk.Entry(self.depFrame, width=15, font=("Arial",15))
        self.dep_name_entry.grid(row=0, column=1, padx=5, pady=30)
        
        dep_amount_label = tk.Label(self.depFrame, text="Enter Amount :", bg="light gray", 
                                   font=("Arial",15,"bold"))
        dep_amount_label.grid(row=1, column=0, padx=20, pady=30)
        self.dep_amount_entry = tk.Entry(self.depFrame, width=15, font=("Arial",15))
        self.dep_amount_entry.grid(row=1, column=1, padx=5, pady=30)
        
        dep = tk.Button(self.depFrame, text="Deposit", bg="light blue", bd=3, 
                          width=10, relief="raised", font=("Arial",15), command=self.deposit_func)
        dep.grid(row=2, column=0, padx=40, pady=150)
        
        closeBtn = tk.Button(self.depFrame, text="Close", bg="light blue", bd=3, 
                             width=10, relief="raised", font=("Arial",15), command=self.close_deposit)
        closeBtn.grid(row=2, column=1, padx=40, pady=150)
    
    def deposit_func(self):
        dname = self.dep_name_entry.get()
        amount = int(self.dep_amount_entry.get())
        
        conn = pymysql.connect(host='localhost', database='bankdb', user='root', password='xerneas31')
        cur = conn.cursor()
        cur.execute("select balance from account where userName=%s", dname)
        
        data = cur.fetchone()
        
        if data:
            balance = data[0]
            if data[0] == None:
                balance = 0
            update = balance + amount
            cur.execute("update account set balance=%s where userName=%s", (update, dname))
            conn.commit()
            conn.close()
            tk.messagebox.showinfo("Success", "Operation was Successfull!")
        else:
            tk.messagebox.showerror("Error", "Invalid Customer Name!")


    def close_deposit(self):
        self.depFrame.destroy()    
        
    def withdraw(self):
        self.wdFrame = tk.Frame(self.root, bg="light gray", bd=5, relief="ridge")
        self.wdFrame.place(x=550, y=120, width=450, height=500)
        
        wd_name_label = tk.Label(self.wdFrame, text="User Name :", bg="light gray", 
                                   font=("Arial",15,"bold"))
        wd_name_label.grid(row=0, column=0, padx=20, pady=30)
        self.wd_name_entry = tk.Entry(self.wdFrame, width=15, font=("Arial",15))
        self.wd_name_entry.grid(row=0, column=1, padx=5, pady=30)
        
        wd_password_label = tk.Label(self.wdFrame, text="Password :", bg="light gray", 
                                  font=("Arial",15,"bold"))
        wd_password_label.grid(row=1, column=0, padx=20, pady=30)
        self.wd_password_entry = tk.Entry(self.wdFrame, width=15, font=("Arial",15))
        self.wd_password_entry.grid(row=1, column=1, padx=5, pady=30)
        
        wd_amount_label = tk.Label(self.wdFrame, text="Enter Amount :", 
                                          bg="light gray", font=("Arial",15,"bold"))
        wd_amount_label.grid(row=2, column=0, padx=20, pady=30)
        self.wd_amount_entry = tk.Entry(self.wdFrame, width=15, font=("Arial",15))
        self.wd_amount_entry.grid(row=2, column=1, padx=5, pady=30)
        
        wd = tk.Button(self.wdFrame, text="Withdraw", bg="light blue", bd=3, 
                          width=10, relief="raised", font=("Arial",15), command=self.withdraw_func)
        wd.grid(row=3, column=0, padx=40, pady=120)
        
        closeBtn = tk.Button(self.wdFrame, text="Close", bg="light blue", bd=3, 
                             width=10, relief="raised", font=("Arial",15), command=self.close_withdraw)
        closeBtn.grid(row=3, column=1, padx=40, pady=120)
    
    def withdraw_func(self):
        wname = self.wd_name_entry.get()
        pwd = self.wd_password_entry.get()
        amount = int(self.wd_amount_entry.get())

        conn = pymysql.connect(host='localhost', database='bankdb', user='root', password='xerneas31')
        cur = conn.cursor()
        cur.execute("select userPw, balance from account where userName=%s", wname)
        
        data = cur.fetchone()
        
        if data:
            if data[0] == pwd:
                if data[1] >= amount:
                    update = data[1] - amount
                    cur.execute("update account set balance=%s where userName=%s", (update, wname))
                    conn.commit()
                    conn.close()
                    tk.messagebox.showinfo("Success", "Operation was Successfull!")
                else:
                    tk.messagebox.showinfo("Error", "Insufficient Balance!")
            else:        
                tk.messagebox.showinfo("Error", "Invalid Customer Password!")
        else:
            tk.messagebox.showerror("Error", "Invalid Customer Name!")
      
    def close_withdraw(self):
        self.wdFrame.destroy()      
        
    
    
    
    
    
    
    
    
    
    
    
    
    
           

root = tk.Tk()
obj = Bank(root)
root.mainloop()





















