import tkinter as tk
from tkinter import messagebox
import pymysql

class Bank():
    
    def __init__(self, root):
        self.root = root
        self.root.title("Bank Management")
        self.current_user = None  # Track logged-in user
        
        scrn_width = self.root.winfo_screenwidth()
        scrn_height = self.root.winfo_screenheight()
        
        self.root.geometry(f"{scrn_width}x{scrn_height}+0+0")
        
        mainLable = tk.Label(self.root, text="Welcome To The HDFC Bank", 
                             font=("Arial", 40, "bold"), bg="light green", bd=5, relief="groove")
        mainLable.pack(side="top", fill="x")
        
        mainFrame = tk.Frame(self.root, bg="light gray", bd=5, relief="groove")
        mainFrame.place(x=550, y=120, width=450, height=350)
        
        newAcBtn = tk.Button(mainFrame, width=20, text="Register", bg="light blue", bd=3, 
                              relief="raised", font=("Arial", 20, "bold"), command=self.newAcc)
        newAcBtn.grid(row=0, column=0, padx=40, pady=50)
        
        openAcBtn = tk.Button(mainFrame, width=20, text="Login", bg="light blue", bd=3, 
                              relief="raised", font=("Arial", 20, "bold"), command=self.loginAcc)
        openAcBtn.grid(row=1, column=0, padx=40, pady=50)
    
    def newAcc(self):
        self.newAccFrame = tk.Frame(self.root, bg="light gray", bd=5, relief="ridge")
        self.newAccFrame.place(x=550, y=120, width=500, height=500)
        
        user_name_label = tk.Label(self.newAccFrame, text="User Name :", bg="light gray", 
                                   font=("Arial",15,"bold"))
        user_name_label.grid(row=0, column=0, padx=20, pady=30)
        self.user_name_entry = tk.Entry(self.newAccFrame, width=20, font=("Arial",15))
        self.user_name_entry.grid(row=0, column=1, padx=5, pady=30)
        
        user_password_label = tk.Label(self.newAccFrame, text="Password :", bg="light gray", 
                                  font=("Arial",15,"bold"))
        user_password_label.grid(row=1, column=0, padx=20, pady=30)
        self.user_password_entry = tk.Entry(self.newAccFrame, width=20, font=("Arial",15), show="*")
        self.user_password_entry.grid(row=1, column=1, padx=5, pady=30)
        
        confirm_password_label = tk.Label(self.newAccFrame, text="Confirm Pasword :", 
                                          bg="light gray", font=("Arial",15,"bold"))
        confirm_password_label.grid(row=2, column=0, padx=20, pady=30)
        self.confirm_password_entry = tk.Entry(self.newAccFrame, width=20, font=("Arial",15), show="*")
        self.confirm_password_entry.grid(row=2, column=1, padx=5, pady=30)
        
        email_label = tk.Label(self.newAccFrame, text="Email :", bg="light gray", 
                                   font=("Arial",15,"bold"))
        email_label.grid(row=3, column=0, padx=20, pady=30)
        self.email_entry = tk.Entry(self.newAccFrame, width=20, font=("Arial",15))
        self.email_entry.grid(row=3, column=1, padx=5, pady=30)
        
        confirm = tk.Button(self.newAccFrame, text="Save", bg="light blue", bd=3, 
                          width=10, relief="raised", font=("Arial",15), command=self.insert_values)
        confirm.grid(row=4, column=0, padx=40, pady=50)
        
        closeBtn = tk.Button(self.newAccFrame, text="Close", bg="light blue", bd=3, 
                             width=10, relief="raised", font=("Arial",15), command=self.close_newAcc)
        closeBtn.grid(row=4, column=1, padx=40, pady=50)
    
    def insert_values(self):
        uName = self.user_name_entry.get()
        uPwd = self.user_password_entry.get()
        cPwd = self.confirm_password_entry.get()
        eM = self.email_entry.get()

        # Check if username is already present in the database
        conn = pymysql.connect(host='localhost', database='bankdb', user='root', password='xerneas31')
        cur = conn.cursor()
        cur.execute("SELECT userName FROM UsersLogin WHERE userName=%s", uName)
        data = cur.fetchone()

        if data:
            tk.messagebox.showerror("Error", "Username already exists! Please choose a different username.")
        elif uPwd != cPwd:
            tk.messagebox.showerror("Error", "Both passwords should match!")
        else:
            cur.execute("INSERT INTO UsersLogin (userName, userPw, Email) VALUES(%s, %s, %s)", (uName, uPwd, eM))
            conn.commit()
            self.clear_values()
            tk.messagebox.showinfo("Success", "New Account is Successfully Created!")
            
        conn.close()
        self.newAccFrame.destroy()
        
    def close_newAcc(self):
        self.newAccFrame.destroy()
        
    def clear_values(self):
        self.user_name_entry.delete(0,tk.END)
        self.user_password_entry.delete(0,tk.END)
        self.confirm_password_entry.delete(0,tk.END)
        
    # def createNewAcc(self):
    #     self.newAccEntryFrame = tk.Frame(self.root, bg="light gray", bd=5, relief="ridge")
    #     self.newAccEntryFrame.place(x=550, y=120, width=500, height=500)
        
    #     account_number_label = tk.Label(self.newAccEntryFrame, text="Acc_No :", bg="light gray", 
    #                                font=("Arial",15,"bold"))
    #     account_number_label.grid(row=0, column=0, padx=20, pady=30)
    #     self.acc_number_entry = tk.Entry(self.newAccEntryFrame, width=15, font=("Arial",15))
    #     self.acc_number_entry.grid(row=0, column=1, padx=5, pady=30)
        
    #     sc_acc_label = tk.Label(self.newAccEntryFrame, text="Saving/Current Acc :", bg="light gray", 
    #                               font=("Arial",15,"bold"))
    #     sc_acc_label.grid(row=1, column=0, padx=20, pady=30)
    #     self.sc_acc_entry = tk.Entry(self.newAccEntryFrame, width=20, font=("Arial",15))
    #     self.sc_acc_entry.grid(row=1, column=1, padx=5, pady=30)
        
    #     op_balance_label = tk.Label(self.newAccEntryFrame, text="Opening balance :", bg="light gray", 
    #                               font=("Arial",15,"bold"))
    #     op_balance_label.grid(row=2, column=0, padx=20, pady=30)
    #     self.op_balance_entry = tk.Entry(self.newAccEntryFrame, width=15, font=("Arial",15), show="*")
    #     self.op_balance_entry.grid(row=2, column=1, padx=5, pady=30)
        
    #     confirm = tk.Button(self.newAccEntryFrame, text="Save", bg="light blue", bd=3, 
    #                       width=10, relief="raised", font=("Arial",15), command=self.insert_acc_values)
    #     confirm.grid(row=3, column=0, padx=40, pady=50)
        
    #     closeBtn = tk.Button(self.newAccEntryFrame, text="Close", bg="light blue", bd=3, 
    #                          width=10, relief="raised", font=("Arial",15), command=self.close_newAccEntry)
    #     closeBtn.grid(row=3, column=1, padx=40, pady=50)
    
        
    # def close_newAccEntry(self):
    #     self.newAccEntryFrame.destroy()
    
    def loginAcc(self):
        self.loginAccFrame = tk.Frame(self.root, bg="light gray", bd=5, relief="ridge")
        self.loginAccFrame.place(x=550, y=120, width=450, height=350)
        
        userAcc_name_label = tk.Label(self.loginAccFrame, text="User Name :", bg="light gray", 
                                   font=("Arial", 15, "bold"))
        userAcc_name_label.grid(row=0, column=0, padx=20, pady=30)
        self.userAcc_name_entry = tk.Entry(self.loginAccFrame, width=15, font=("Arial", 15))
        self.userAcc_name_entry.grid(row=0, column=1, padx=5, pady=30)
        
        userAcc_pass_label = tk.Label(self.loginAccFrame, text="Password :", bg="light gray", 
                                  font=("Arial", 15, "bold"))
        userAcc_pass_label.grid(row=1, column=0, padx=20, pady=30)
        self.userAcc_pass_entry = tk.Entry(self.loginAccFrame, width=15, font=("Arial", 15), show="*")
        self.userAcc_pass_entry.grid(row=1, column=1, padx=5, pady=30)
        
        login = tk.Button(self.loginAccFrame, text="Login", bg="light blue", bd=3, 
                          width=10, relief="raised", font=("Arial", 15), command=self.openAcc)
        login.grid(row=2, column=0, padx=40, pady=50)
        
        closeBtn = tk.Button(self.loginAccFrame, text="Close", bg="light blue", bd=3, 
                             width=10, relief="raised", font=("Arial",15), command=self.close_loginAcc)
        closeBtn.grid(row=2, column=1, padx=40, pady=50)
        
    def close_loginAcc(self):
        self.loginAccFrame.destroy()
        
    def openAcc(self):
        name = self.userAcc_name_entry.get()
        pwd = self.userAcc_pass_entry.get()
        
        conn = pymysql.connect(host='localhost', database='bankdb', user='root', password='xerneas31')
        cur = conn.cursor()
        cur.execute("SELECT userPw FROM UsersLogin WHERE userName=%s", name)
        data = cur.fetchone()
        conn.close()
        
        if data and data[0] == pwd:
            self.current_user = name  # Set session
            tk.messagebox.showinfo("Success", "Login Successful!")
            self.showAccountMenu()
        else:
            tk.messagebox.showerror("Error", "Invalid Username or Password!")
    
    def showAccountMenu(self):
        self.accountFrame = tk.Frame(self.root, bg="light gray", bd=5, relief="ridge")
        self.accountFrame.place(x=550, y=120, width=450, height=500)
        
        openAcc = tk.Button(self.accountFrame, width=20, text="Create New Account", bg="light blue", bd=3, 
                           relief="raised", font=("Arial", 20, "bold"))
        openAcc.grid(row=0, column=0, padx=40, pady=50)
        
        depBtn = tk.Button(self.accountFrame, width=20, text="Deposit", bg="light blue", bd=3, 
                            relief="raised", font=("Arial", 20, "bold"), command=self.deposit)
        depBtn.grid(row=1, column=0, padx=40, pady=50)
        
        wdBtn = tk.Button(self.accountFrame, width=20, text="Withdraw", bg="light blue", bd=3, 
                           relief="raised", font=("Arial", 20, "bold"), command=self.withdraw)
        wdBtn.grid(row=2, column=0, padx=40, pady=50)
    
    def deposit(self):
        amount = int(tk.simpledialog.askstring("Deposit", "Enter Amount:"))
        
        if self.current_user:
            conn = pymysql.connect(host='localhost', database='bankdb', user='root', password='xerneas31')
            cur = conn.cursor()
            cur.execute("UPDATE UserAccounts SET balance = balance + %s WHERE userName = %s", (amount, self.current_user))
            conn.commit()
            conn.close()
            tk.messagebox.showinfo("Success", "Deposit Successful!")
        else:
            tk.messagebox.showerror("Error", "No User Logged In!")
    
    def withdraw(self):
        amount = int(tk.simpledialog.askstring("Withdraw", "Enter Amount:"))
        
        if self.current_user:
            conn = pymysql.connect(host='localhost', database='bankdb', user='root', password='xerneas31')
            cur = conn.cursor()
            cur.execute("SELECT balance FROM UserAccounts WHERE userName = %s", (self.current_user,))
            data = cur.fetchone()
            
            if data and data[0] >= amount:
                cur.execute("UPDATE UserAccounts SET balance = balance - %s WHERE userName = %s", (amount, self.current_user))
                conn.commit()
                tk.messagebox.showinfo("Success", "Withdrawal Successful!")
            else:
                tk.messagebox.showerror("Error", "Insufficient Balance!")
            
            conn.close()
        else:
            tk.messagebox.showerror("Error", "No User Logged In!")
        
root = tk.Tk()
obj = Bank(root)
root.mainloop()
