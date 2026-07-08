import tkinter as tk
from tkinter import ttk, filedialog, messagebox
import pandas as pd
import os
import matplotlib.pyplot as plt

DEFAULT_COLUMNS = ["EmployeeID", "Name", "Department", "Salary", "Age", "City"]
DEFAULT_FILE = "employees.csv"


class EmployeeSystem:
    def __init__(self):
        self.current_file = DEFAULT_FILE
        self.df = pd.DataFrame(columns=DEFAULT_COLUMNS)

        self.ensure_default_csv()
        self.load_default_data()

        self.root = tk.Tk()
        self.login_window = LoginWindow(self.root, self)
        self.root.mainloop()

    # ---------- DATA ----------
    def ensure_default_csv(self):
        if not os.path.exists(DEFAULT_FILE):
            sample_df = pd.DataFrame([
                [101, "Aman", "HR", 40000, 25, "Delhi"],
                [102, "Riya", "IT", 60000, 28, "Mumbai"],
                [103, "Karan", "Finance", 55000, 30, "Chandigarh"],
                [104, "Simran", "IT", 70000, 27, "Amritsar"],
                [105, "Rahul", "HR", 45000, 29, "Ludhiana"],
                [106, "Neha", "Marketing", 52000, 26, "Jaipur"]
            ], columns=DEFAULT_COLUMNS)
            sample_df.to_csv(DEFAULT_FILE, index=False)

    def load_default_data(self):
        try:
            self.df = pd.read_csv(DEFAULT_FILE)
            self.df = self.df[DEFAULT_COLUMNS]
            self.current_file = DEFAULT_FILE
        except Exception:
            self.df = pd.DataFrame(columns=DEFAULT_COLUMNS)

    def load_csv(self):
        file_path = filedialog.askopenfilename(
            title="Select Employee CSV File",
            filetypes=[("CSV Files", "*.csv")]
        )
        if not file_path:
            return False

        try:
            df = pd.read_csv(file_path)

            for col in DEFAULT_COLUMNS:
                if col not in df.columns:
                    messagebox.showerror("Invalid CSV", f"Column '{col}' is missing.")
                    return False

            self.df = df[DEFAULT_COLUMNS].copy()
            self.current_file = file_path
            return True
        except Exception as e:
            messagebox.showerror("Error", f"Failed to load CSV file.\n{e}")
            return False

    def save_csv(self):
        try:
            self.df.to_csv(self.current_file, index=False)
            return True
        except Exception as e:
            messagebox.showerror("Error", f"Could not save CSV file.\n{e}")
            return False

    # ---------- STATS ----------
    def get_total_employees(self):
        return len(self.df)

    def get_average_salary(self):
        if self.df.empty:
            return 0
        return self.df["Salary"].astype(float).mean()

    def get_highest_salary(self):
        if self.df.empty:
            return 0
        return self.df["Salary"].astype(float).max()

    def get_total_departments(self):
        if self.df.empty:
            return 0
        return self.df["Department"].nunique()


# =========================================================
# LOGIN WINDOW
# =========================================================
class LoginWindow:
    def __init__(self, root, system):
        self.root = root
        self.system = system

        self.root.title("Employee Data Analysis System - Login")
        self.root.geometry("420x300")
        self.root.configure(bg="#eaf2f8")
        self.root.resizable(False, False)

        tk.Label(
            self.root,
            text="Employee Data Analysis System",
            font=("Arial", 18, "bold"),
            bg="#eaf2f8",
            fg="#1f3b4d"
        ).pack(pady=20)

        tk.Label(self.root, text="Username", font=("Arial", 11, "bold"), bg="#eaf2f8").pack(pady=5)
        self.username_entry = tk.Entry(self.root, font=("Arial", 11), width=25)
        self.username_entry.pack()

        tk.Label(self.root, text="Password", font=("Arial", 11, "bold"), bg="#eaf2f8").pack(pady=8)
        self.password_entry = tk.Entry(self.root, font=("Arial", 11), width=25, show="*")
        self.password_entry.pack()

        tk.Button(
            self.root,
            text="Login",
            font=("Arial", 11, "bold"),
            bg="#2e86c1",
            fg="white",
            width=15,
            command=self.login
        ).pack(pady=22)

        tk.Label(
            self.root,
            text="Demo Login: admin / 1234",
            font=("Arial", 10, "italic"),
            bg="#eaf2f8",
            fg="gray"
        ).pack()

        self.root.bind("<Return>", lambda event: self.login())

    def login(self):
        username = self.username_entry.get().strip()
        password = self.password_entry.get().strip()

        if username == "admin" and password == "1234":
            self.root.withdraw()
            DashboardWindow(self.root, self.system)
        else:
            messagebox.showerror("Login Failed", "Invalid username or password!")


# =========================================================
# DASHBOARD WINDOW
# =========================================================
class DashboardWindow:
    def __init__(self, parent, system):
        self.parent = parent
        self.system = system

        self.window = tk.Toplevel(parent)
        self.window.title("Dashboard - Employee Data Analysis System")
        self.window.geometry("1100x650")
        self.window.configure(bg="#f4f6f7")
        self.window.protocol("WM_DELETE_WINDOW", self.logout)

        tk.Label(
            self.window,
            text="Employee Data Analysis System",
            font=("Arial", 24, "bold"),
            bg="#f4f6f7",
            fg="#1f3b4d"
        ).pack(pady=15)

        # Dashboard Cards
        card_frame = tk.Frame(self.window, bg="#f4f6f7")
        card_frame.pack(fill="x", padx=20, pady=10)

        self.total_var = tk.StringVar()
        self.avg_var = tk.StringVar()
        self.high_var = tk.StringVar()
        self.dept_var = tk.StringVar()

        self.create_card(card_frame, "Total Employees", self.total_var, 0, "#1abc9c")
        self.create_card(card_frame, "Average Salary", self.avg_var, 1, "#3498db")
        self.create_card(card_frame, "Highest Salary", self.high_var, 2, "#e67e22")
        self.create_card(card_frame, "Total Departments", self.dept_var, 3, "#9b59b6")

        # Buttons
        btn_frame = tk.Frame(self.window, bg="#f4f6f7")
        btn_frame.pack(pady=25)

        buttons = [
            ("Manage Employees", "#27ae60", self.open_manage_window),
            ("Search / Filter", "#2980b9", self.open_search_window),
            ("Reports", "#8e44ad", self.open_reports_window),
            ("Graphs", "#d35400", self.open_graphs_window),
            ("Load CSV", "#16a085", self.load_csv),
            ("Save CSV", "#2c3e50", self.save_csv),
            ("Refresh Dashboard", "#7f8c8d", self.refresh_dashboard),
            ("Logout", "#c0392b", self.logout)
        ]

        for i, (text, color, cmd) in enumerate(buttons):
            tk.Button(
                btn_frame,
                text=text,
                width=18,
                bg=color,
                fg="white",
                font=("Arial", 12, "bold"),
                command=cmd
            ).grid(row=i // 2, column=i % 2, padx=15, pady=12)

        self.status_label = tk.Label(
            self.window,
            text="Welcome to the Employee Data Analysis Dashboard",
            font=("Arial", 12, "bold"),
            bg="#f4f6f7",
            fg="#117864"
        )
        self.status_label.pack(pady=10)

        self.refresh_dashboard()

    def create_card(self, parent, title, variable, col, color):
        frame = tk.Frame(parent, bg=color, width=220, height=100)
        frame.grid(row=0, column=col, padx=10, pady=5, sticky="nsew")
        parent.grid_columnconfigure(col, weight=1)

        tk.Label(frame, text=title, bg=color, fg="white",
                 font=("Arial", 12, "bold")).pack(pady=(15, 5))
        tk.Label(frame, textvariable=variable, bg=color, fg="white",
                 font=("Arial", 18, "bold")).pack()

    def refresh_dashboard(self):
        self.total_var.set(str(self.system.get_total_employees()))
        self.avg_var.set(f"{self.system.get_average_salary():.2f}")
        self.high_var.set(f"{self.system.get_highest_salary():.2f}")
        self.dept_var.set(str(self.system.get_total_departments()))
        self.status_label.config(text="Dashboard refreshed successfully.")

    def load_csv(self):
        if self.system.load_csv():
            self.refresh_dashboard()
            self.status_label.config(text="CSV loaded successfully.")

    def save_csv(self):
        if self.system.save_csv():
            self.status_label.config(text="CSV saved successfully.")
            messagebox.showinfo("Saved", "Employee data saved successfully.")

    def open_manage_window(self):
        ManageEmployeesWindow(self.window, self.system, self.refresh_dashboard)

    def open_search_window(self):
        SearchFilterWindow(self.window, self.system)

    def open_reports_window(self):
        ReportsWindow(self.window, self.system)

    def open_graphs_window(self):
        GraphsWindow(self.window, self.system)

    def logout(self):
        self.window.destroy()
        self.parent.deiconify()


# =========================================================
# MANAGE EMPLOYEES WINDOW
# =========================================================
class ManageEmployeesWindow:
    def __init__(self, parent, system, refresh_callback):
        self.system = system
        self.refresh_callback = refresh_callback

        self.window = tk.Toplevel(parent)
        self.window.title("Manage Employees")
        self.window.geometry("1450x760")
        self.window.minsize(1200, 650)
        self.window.configure(bg="#f4f6f7")

        # =========================
        # TITLE
        # =========================
        tk.Label(
            self.window,
            text="Manage Employees",
            font=("Arial", 22, "bold"),
            bg="#f4f6f7",
            fg="#1f3b4d"
        ).pack(pady=(10, 5))

        # =========================
        # MAIN CONTAINER
        # =========================
        main_frame = tk.Frame(self.window, bg="#f4f6f7")
        main_frame.pack(fill="both", expand=True, padx=12, pady=8)

        # ==========================================
        # LEFT SIDE = SCROLLABLE FORM PANEL
        # ==========================================
        left_outer = tk.Frame(main_frame, bg="#f4f6f7", width=370)
        left_outer.pack(side="left", fill="y", padx=(0, 12))
        left_outer.pack_propagate(False)

        left_canvas = tk.Canvas(
            left_outer,
            bg="#f4f6f7",
            highlightthickness=0,
            bd=0
        )
        left_scrollbar = ttk.Scrollbar(left_outer, orient="vertical", command=left_canvas.yview)
        left_canvas.configure(yscrollcommand=left_scrollbar.set)

        left_scrollbar.pack(side="right", fill="y")
        left_canvas.pack(side="left", fill="both", expand=True)

        left_frame = tk.Frame(left_canvas, bg="#f4f6f7")
        canvas_window = left_canvas.create_window((0, 0), window=left_frame, anchor="nw")

        def on_left_frame_configure(event):
            left_canvas.configure(scrollregion=left_canvas.bbox("all"))

        def on_left_canvas_configure(event):
            left_canvas.itemconfig(canvas_window, width=event.width)

        left_frame.bind("<Configure>", on_left_frame_configure)
        left_canvas.bind("<Configure>", on_left_canvas_configure)

        # mouse wheel scroll only while pointer is over left panel
        def _on_mousewheel(event):
            left_canvas.yview_scroll(int(-1 * (event.delta / 120)), "units")

        def bind_mousewheel(_event):
            left_canvas.bind_all("<MouseWheel>", _on_mousewheel)

        def unbind_mousewheel(_event):
            left_canvas.unbind_all("<MouseWheel>")

        left_canvas.bind("<Enter>", bind_mousewheel)
        left_canvas.bind("<Leave>", unbind_mousewheel)

        # ==========================================
        # RIGHT SIDE = TABLE PANEL
        # ==========================================
        right_frame = tk.Frame(main_frame, bg="#f4f6f7")
        right_frame.pack(side="right", fill="both", expand=True)

        # ==================================================
        # LEFT PANEL - EMPLOYEE FORM
        # ==================================================
        form_frame = tk.LabelFrame(
            left_frame,
            text="Employee Details",
            font=("Arial", 12, "bold"),
            bg="#f4f6f7",
            padx=10,
            pady=8
        )
        form_frame.pack(fill="x", pady=6)

        labels = ["Employee ID", "Name", "Department", "Salary", "Age", "City"]
        self.entries = {}

        for label in labels:
            tk.Label(
                form_frame,
                text=label,
                font=("Arial", 10, "bold"),
                bg="#f4f6f7"
            ).pack(anchor="w", pady=(6, 2))

            entry = tk.Entry(form_frame, font=("Arial", 10))
            entry.pack(fill="x", pady=(0, 4), ipady=3)
            self.entries[label] = entry

        # ==================================================
        # LEFT PANEL - ACTION BUTTONS
        # ==================================================
        action_frame = tk.LabelFrame(
            left_frame,
            text="Actions",
            font=("Arial", 12, "bold"),
            bg="#f4f6f7",
            padx=10,
            pady=8
        )
        action_frame.pack(fill="x", pady=6)

        tk.Button(
            action_frame,
            text="Add Employee",
            bg="#27ae60",
            fg="white",
            font=("Arial", 10, "bold"),
            command=self.add_employee
        ).pack(fill="x", pady=4, ipady=3)

        tk.Button(
            action_frame,
            text="Update Employee",
            bg="#f39c12",
            fg="white",
            font=("Arial", 10, "bold"),
            command=self.update_employee
        ).pack(fill="x", pady=4, ipady=3)

        tk.Button(
            action_frame,
            text="Delete Employee",
            bg="#c0392b",
            fg="white",
            font=("Arial", 10, "bold"),
            command=self.delete_employee
        ).pack(fill="x", pady=4, ipady=3)

        tk.Button(
            action_frame,
            text="Clear Fields",
            bg="#7f8c8d",
            fg="white",
            font=("Arial", 10, "bold"),
            command=self.clear_fields
        ).pack(fill="x", pady=4, ipady=3)

        tk.Button(
            action_frame,
            text="Save CSV",
            bg="#2c3e50",
            fg="white",
            font=("Arial", 10, "bold"),
            command=self.save_csv
        ).pack(fill="x", pady=4, ipady=3)

        # ==================================================
        # LEFT PANEL - HELP / INFO
        # ==================================================
        info_frame = tk.LabelFrame(
            left_frame,
            text="Instructions",
            font=("Arial", 12, "bold"),
            bg="#f4f6f7",
            padx=10,
            pady=8
        )
        info_frame.pack(fill="x", pady=6)

        tk.Label(
            info_frame,
            text=(
                "• Fill all fields before adding or updating.\n"
                "• Employee ID must be unique.\n"
                "• Click a row from the table to edit or delete it.\n"
                "• Use Save CSV after making changes."
            ),
            justify="left",
            anchor="w",
            font=("Arial", 10),
            bg="#f4f6f7",
            fg="#2c3e50"
        ).pack(fill="x")

        # Enter key shortcuts
        self.entries["Employee ID"].bind("<Return>", lambda e: self.entries["Name"].focus_set())
        self.entries["Name"].bind("<Return>", lambda e: self.entries["Department"].focus_set())
        self.entries["Department"].bind("<Return>", lambda e: self.entries["Salary"].focus_set())
        self.entries["Salary"].bind("<Return>", lambda e: self.entries["Age"].focus_set())
        self.entries["Age"].bind("<Return>", lambda e: self.entries["City"].focus_set())
        self.entries["City"].bind("<Return>", lambda e: self.add_employee())

        # ==================================================
        # RIGHT PANEL - STATUS + TABLE
        # ==================================================
        self.status_label = tk.Label(
            right_frame,
            text="Manage employee records from the form on the left.",
            font=("Arial", 11, "bold"),
            bg="#f4f6f7",
            fg="#117864",
            anchor="w"
        )
        self.status_label.pack(fill="x", pady=(0, 8))

        table_outer = tk.Frame(right_frame, bg="#f4f6f7")
        table_outer.pack(fill="both", expand=True)

        table_container = tk.Frame(table_outer)
        table_container.pack(fill="both", expand=True)

        self.tree = ttk.Treeview(table_container, show="headings")
        self.tree.pack(side="left", fill="both", expand=True)

        scrollbar_y = ttk.Scrollbar(table_container, orient="vertical", command=self.tree.yview)
        scrollbar_y.pack(side="right", fill="y")

        scrollbar_x = ttk.Scrollbar(table_outer, orient="horizontal", command=self.tree.xview)
        scrollbar_x.pack(fill="x")

        self.tree.configure(
            yscrollcommand=scrollbar_y.set,
            xscrollcommand=scrollbar_x.set
        )

        self.tree.bind("<<TreeviewSelect>>", self.on_row_select)

        self.display_data()

    # =========================
    # DISPLAY TABLE DATA
    # =========================
    def display_data(self):
        df = self.system.df.copy()

        self.tree.delete(*self.tree.get_children())
        self.tree["columns"] = list(df.columns)

        for col in df.columns:
            self.tree.heading(col, text=col)
            self.tree.column(col, width=150, anchor="center")

        for _, row in df.iterrows():
            self.tree.insert("", "end", values=list(row))

    # =========================
    # CLEAR FORM FIELDS
    # =========================
    def clear_fields(self):
        for entry in self.entries.values():
            entry.delete(0, tk.END)

    # =========================
    # GET FORM DATA
    # =========================
    def get_form_data(self):
        return (
            self.entries["Employee ID"].get().strip(),
            self.entries["Name"].get().strip(),
            self.entries["Department"].get().strip(),
            self.entries["Salary"].get().strip(),
            self.entries["Age"].get().strip(),
            self.entries["City"].get().strip()
        )

    # =========================
    # VALIDATE DATA
    # =========================
    def validate_data(self, emp_id, name, dept, salary, age, city):
        if not all([emp_id, name, dept, salary, age, city]):
            messagebox.showwarning("Missing Data", "Please fill all fields.")
            return False

        if not emp_id.isdigit():
            messagebox.showerror("Invalid ID", "Employee ID must be numeric.")
            return False

        try:
            salary = float(salary)
            age = int(age)
        except ValueError:
            messagebox.showerror("Invalid Input", "Salary must be numeric and Age must be integer.")
            return False

        if salary < 0:
            messagebox.showerror("Invalid Salary", "Salary cannot be negative.")
            return False

        if age <= 0 or age > 100:
            messagebox.showerror("Invalid Age", "Age should be between 1 and 100.")
            return False

        return True

    # =========================
    # ADD EMPLOYEE
    # =========================
    def add_employee(self):
        emp_id, name, dept, salary, age, city = self.get_form_data()

        if not self.validate_data(emp_id, name, dept, salary, age, city):
            return

        if str(emp_id) in self.system.df["EmployeeID"].astype(str).values:
            messagebox.showerror("Duplicate ID", "Employee ID already exists.")
            return

        new_row = {
            "EmployeeID": int(emp_id),
            "Name": name,
            "Department": dept,
            "Salary": float(salary),
            "Age": int(age),
            "City": city
        }

        self.system.df = pd.concat([self.system.df, pd.DataFrame([new_row])], ignore_index=True)
        self.display_data()
        self.clear_fields()
        self.refresh_callback()
        self.status_label.config(text=f"Employee '{name}' added successfully.")

    # =========================
    # UPDATE EMPLOYEE
    # =========================
    def update_employee(self):
        selected = self.tree.selection()
        if not selected:
            messagebox.showwarning("Select Row", "Please select an employee to update.")
            return

        emp_id, name, dept, salary, age, city = self.get_form_data()

        if not self.validate_data(emp_id, name, dept, salary, age, city):
            return

        old_emp_id = str(self.tree.item(selected[0], "values")[0])

        if emp_id != old_emp_id and str(emp_id) in self.system.df["EmployeeID"].astype(str).values:
            messagebox.showerror("Duplicate ID", "New Employee ID already exists.")
            return

        row_index = self.system.df[self.system.df["EmployeeID"].astype(str) == old_emp_id].index
        if len(row_index) == 0:
            messagebox.showerror("Error", "Selected employee not found.")
            return

        idx = row_index[0]
        self.system.df.loc[idx, "EmployeeID"] = int(emp_id)
        self.system.df.loc[idx, "Name"] = name
        self.system.df.loc[idx, "Department"] = dept
        self.system.df.loc[idx, "Salary"] = float(salary)
        self.system.df.loc[idx, "Age"] = int(age)
        self.system.df.loc[idx, "City"] = city

        self.display_data()
        self.refresh_callback()
        self.status_label.config(text=f"Employee '{name}' updated successfully.")

    # =========================
    # DELETE EMPLOYEE
    # =========================
    def delete_employee(self):
        selected = self.tree.selection()
        if not selected:
            messagebox.showwarning("Select Row", "Please select an employee to delete.")
            return

        confirm = messagebox.askyesno("Confirm Delete", "Do you want to delete this employee?")
        if not confirm:
            return

        emp_id = str(self.tree.item(selected[0], "values")[0])
        self.system.df = self.system.df[
            self.system.df["EmployeeID"].astype(str) != emp_id
        ].reset_index(drop=True)

        self.display_data()
        self.clear_fields()
        self.refresh_callback()
        self.status_label.config(text=f"Employee ID {emp_id} deleted successfully.")

    # =========================
    # SAVE CSV
    # =========================
    def save_csv(self):
        if self.system.save_csv():
            messagebox.showinfo("Saved", "Employee data saved successfully.")
            self.status_label.config(text="CSV saved successfully.")

    # =========================
    # FILL FORM WHEN ROW SELECTED
    # =========================
    def on_row_select(self, event):
        selected = self.tree.selection()
        if not selected:
            return

        values = self.tree.item(selected[0], "values")
        if not values:
            return

        self.clear_fields()
        self.entries["Employee ID"].insert(0, values[0])
        self.entries["Name"].insert(0, values[1])
        self.entries["Department"].insert(0, values[2])
        self.entries["Salary"].insert(0, values[3])
        self.entries["Age"].insert(0, values[4])
        self.entries["City"].insert(0, values[5])

# =========================================================
# SEARCH / FILTER WINDOW
# =========================================================
class SearchFilterWindow:
    def __init__(self, parent, system):
        self.system = system
        self.current_view_df = self.system.df.copy()

        self.window = tk.Toplevel(parent)
        self.window.title("Search / Filter Employees")
        self.window.geometry("1450x760")
        self.window.minsize(1200, 650)
        self.window.configure(bg="#f4f6f7")

        # =========================
        # TITLE
        # =========================
        title_label = tk.Label(
            self.window,
            text="Search / Filter Employees",
            font=("Arial", 22, "bold"),
            bg="#f4f6f7",
            fg="#1f3b4d"
        )
        title_label.pack(pady=(10, 5))

        # =========================
        # MAIN CONTAINER
        # =========================
        main_frame = tk.Frame(self.window, bg="#f4f6f7")
        main_frame.pack(fill="both", expand=True, padx=12, pady=8)

        # ==========================================
        # LEFT SIDE = SCROLLABLE CONTROL PANEL
        # ==========================================
        left_outer = tk.Frame(main_frame, bg="#f4f6f7", width=360)
        left_outer.pack(side="left", fill="y", padx=(0, 12))
        left_outer.pack_propagate(False)

        # Canvas + scrollbar for left panel
        left_canvas = tk.Canvas(
            left_outer,
            bg="#f4f6f7",
            highlightthickness=0,
            bd=0
        )
        left_scrollbar = ttk.Scrollbar(left_outer, orient="vertical", command=left_canvas.yview)
        left_canvas.configure(yscrollcommand=left_scrollbar.set)

        left_scrollbar.pack(side="right", fill="y")
        left_canvas.pack(side="left", fill="both", expand=True)

        # Inner scrollable frame
        left_frame = tk.Frame(left_canvas, bg="#f4f6f7")
        canvas_window = left_canvas.create_window((0, 0), window=left_frame, anchor="nw")

        def on_left_frame_configure(event):
            left_canvas.configure(scrollregion=left_canvas.bbox("all"))

        def on_left_canvas_configure(event):
            left_canvas.itemconfig(canvas_window, width=event.width)

        left_frame.bind("<Configure>", on_left_frame_configure)
        left_canvas.bind("<Configure>", on_left_canvas_configure)

        # Mousewheel scroll for left panel
        def _on_mousewheel(event):
            left_canvas.yview_scroll(int(-1 * (event.delta / 120)), "units")

        left_canvas.bind_all("<MouseWheel>", _on_mousewheel)

        # ==========================================
        # RIGHT SIDE = TABLE PANEL
        # ==========================================
        right_frame = tk.Frame(main_frame, bg="#f4f6f7")
        right_frame.pack(side="right", fill="both", expand=True)

        # ==================================================
        # LEFT PANEL - SEARCH SECTION
        # ==================================================
        search_frame = tk.LabelFrame(
            left_frame,
            text="Search",
            font=("Arial", 12, "bold"),
            bg="#f4f6f7",
            padx=10,
            pady=8
        )
        search_frame.pack(fill="x", pady=6)

        tk.Label(
            search_frame,
            text="Search by ID / Name / City",
            font=("Arial", 10, "bold"),
            bg="#f4f6f7"
        ).pack(anchor="w", pady=(0, 4))

        self.search_entry = tk.Entry(search_frame, font=("Arial", 10), width=28)
        self.search_entry.pack(fill="x", pady=4, ipady=3)

        tk.Button(
            search_frame,
            text="Search",
            bg="#2980b9",
            fg="white",
            font=("Arial", 10, "bold"),
            command=self.search_employee
        ).pack(fill="x", pady=4, ipady=3)

        # ==================================================
        # LEFT PANEL - SALARY FILTER
        # ==================================================
        salary_frame = tk.LabelFrame(
            left_frame,
            text="Salary Filter",
            font=("Arial", 12, "bold"),
            bg="#f4f6f7",
            padx=10,
            pady=8
        )
        salary_frame.pack(fill="x", pady=6)

        tk.Label(
            salary_frame,
            text="Show salary greater than",
            font=("Arial", 10, "bold"),
            bg="#f4f6f7"
        ).pack(anchor="w", pady=(0, 4))

        self.salary_entry = tk.Entry(salary_frame, font=("Arial", 10), width=28)
        self.salary_entry.pack(fill="x", pady=4, ipady=3)

        tk.Button(
            salary_frame,
            text="Filter Salary",
            bg="#d35400",
            fg="white",
            font=("Arial", 10, "bold"),
            command=self.filter_salary
        ).pack(fill="x", pady=4, ipady=3)

        # ==================================================
        # LEFT PANEL - AGE FILTER
        # ==================================================
        age_frame = tk.LabelFrame(
            left_frame,
            text="Age Filter",
            font=("Arial", 12, "bold"),
            bg="#f4f6f7",
            padx=10,
            pady=8
        )
        age_frame.pack(fill="x", pady=6)

        tk.Label(
            age_frame,
            text="Choose operator and age",
            font=("Arial", 10, "bold"),
            bg="#f4f6f7"
        ).pack(anchor="w", pady=(0, 4))

        age_row = tk.Frame(age_frame, bg="#f4f6f7")
        age_row.pack(fill="x", pady=4)

        self.age_operator_var = tk.StringVar(value=">")
        self.age_operator_combo = ttk.Combobox(
            age_row,
            textvariable=self.age_operator_var,
            values=[">", "<", "="],
            state="readonly",
            width=5
        )
        self.age_operator_combo.pack(side="left", padx=(0, 8))

        self.age_entry = tk.Entry(age_row, font=("Arial", 10), width=18)
        self.age_entry.pack(side="left", fill="x", expand=True, ipady=3)

        tk.Button(
            age_frame,
            text="Filter Age",
            bg="#c0392b",
            fg="white",
            font=("Arial", 10, "bold"),
            command=self.filter_age
        ).pack(fill="x", pady=4, ipady=3)

        # ==================================================
        # LEFT PANEL - DEPARTMENT FILTER
        # ==================================================
        dept_frame = tk.LabelFrame(
            left_frame,
            text="Department Filter",
            font=("Arial", 12, "bold"),
            bg="#f4f6f7",
            padx=10,
            pady=8
        )
        dept_frame.pack(fill="x", pady=6)

        tk.Label(
            dept_frame,
            text="Select a department",
            font=("Arial", 10, "bold"),
            bg="#f4f6f7"
        ).pack(anchor="w", pady=(0, 4))

        self.dept_var = tk.StringVar()
        self.dept_combo = ttk.Combobox(
            dept_frame,
            textvariable=self.dept_var,
            state="readonly"
        )
        self.dept_combo.pack(fill="x", pady=4)

        tk.Button(
            dept_frame,
            text="Filter Department",
            bg="#16a085",
            fg="white",
            font=("Arial", 10, "bold"),
            command=self.filter_department
        ).pack(fill="x", pady=4, ipady=3)

        # ==================================================
        # LEFT PANEL - SORT
        # ==================================================
        sort_frame = tk.LabelFrame(
            left_frame,
            text="Sort Data",
            font=("Arial", 12, "bold"),
            bg="#f4f6f7",
            padx=10,
            pady=8
        )
        sort_frame.pack(fill="x", pady=6)

        tk.Label(
            sort_frame,
            text="Sort current table by",
            font=("Arial", 10, "bold"),
            bg="#f4f6f7"
        ).pack(anchor="w", pady=(0, 4))

        self.sort_var = tk.StringVar(value="Name")
        self.sort_combo = ttk.Combobox(
            sort_frame,
            textvariable=self.sort_var,
            values=["Name", "Salary", "Age", "Department", "City"],
            state="readonly"
        )
        self.sort_combo.pack(fill="x", pady=4)

        tk.Button(
            sort_frame,
            text="Sort",
            bg="#8e44ad",
            fg="white",
            font=("Arial", 10, "bold"),
            command=self.sort_data
        ).pack(fill="x", pady=4, ipady=3)

        # ==================================================
        # LEFT PANEL - ACTIONS
        # ==================================================
        action_frame = tk.LabelFrame(
            left_frame,
            text="Actions",
            font=("Arial", 12, "bold"),
            bg="#f4f6f7",
            padx=10,
            pady=8
        )
        action_frame.pack(fill="x", pady=6)

        tk.Button(
            action_frame,
            text="Show All",
            bg="#5d6d7e",
            fg="white",
            font=("Arial", 10, "bold"),
            command=self.show_all
        ).pack(fill="x", pady=4, ipady=3)

        tk.Button(
            action_frame,
            text="Reset",
            bg="#7f8c8d",
            fg="white",
            font=("Arial", 10, "bold"),
            command=self.reset_filters
        ).pack(fill="x", pady=4, ipady=3)

        tk.Button(
            action_frame,
            text="Export Result CSV",
            bg="#e91e63",
            fg="white",
            font=("Arial", 10, "bold"),
            command=self.export_csv
        ).pack(fill="x", pady=4, ipady=3)

        # Optional Enter shortcuts
        self.search_entry.bind("<Return>", lambda event: self.search_employee())
        self.salary_entry.bind("<Return>", lambda event: self.filter_salary())
        self.age_entry.bind("<Return>", lambda event: self.filter_age())

        # ==================================================
        # RIGHT PANEL - STATUS + TABLE
        # ==================================================
        self.status_label = tk.Label(
            right_frame,
            text="Use the controls on the left to search, filter, sort, or export employee data.",
            font=("Arial", 11, "bold"),
            bg="#f4f6f7",
            fg="#117864",
            anchor="w"
        )
        self.status_label.pack(fill="x", pady=(0, 8))

        table_outer = tk.Frame(right_frame, bg="#f4f6f7")
        table_outer.pack(fill="both", expand=True)

        table_container = tk.Frame(table_outer)
        table_container.pack(fill="both", expand=True)

        self.tree = ttk.Treeview(table_container, show="headings")
        self.tree.pack(side="left", fill="both", expand=True)

        scrollbar_y = ttk.Scrollbar(table_container, orient="vertical", command=self.tree.yview)
        scrollbar_y.pack(side="right", fill="y")

        scrollbar_x = ttk.Scrollbar(table_outer, orient="horizontal", command=self.tree.xview)
        scrollbar_x.pack(fill="x")

        self.tree.configure(
            yscrollcommand=scrollbar_y.set,
            xscrollcommand=scrollbar_x.set
        )

        self.load_departments()
        self.display_data(self.current_view_df)

    # =========================
    # LOAD DEPARTMENTS
    # =========================
    def load_departments(self):
        if self.system.df.empty:
            self.dept_combo["values"] = []
            return

        departments = (
            self.system.df["Department"]
            .dropna()
            .astype(str)
            .str.strip()
            .unique()
            .tolist()
        )
        departments = sorted(departments)
        self.dept_combo["values"] = departments

    # =========================
    # DISPLAY DATA
    # =========================
    def display_data(self, df):
        self.tree.delete(*self.tree.get_children())
        self.tree["columns"] = list(df.columns)

        for col in df.columns:
            self.tree.heading(col, text=col)
            self.tree.column(col, width=150, anchor="center")

        for _, row in df.iterrows():
            self.tree.insert("", "end", values=list(row))

        self.current_view_df = df.copy()

    # =========================
    # SHOW ALL DATA
    # =========================
    def show_all(self):
        self.display_data(self.system.df)
        self.status_label.config(text="Showing all employee records.")
        self.load_departments()

    # =========================
    # SEARCH EMPLOYEE
    # =========================
    def search_employee(self):
        if self.system.df.empty:
            messagebox.showwarning("No Data", "No employee data available.")
            return

        query = self.search_entry.get().strip().lower()
        if not query:
            messagebox.showwarning("Search", "Please enter a value to search.")
            return

        df = self.system.df.copy()

        result = df[
            df["EmployeeID"].astype(str).str.lower().str.contains(query, na=False) |
            df["Name"].astype(str).str.lower().str.contains(query, na=False) |
            df["City"].astype(str).str.lower().str.contains(query, na=False)
        ]

        if result.empty:
            messagebox.showinfo("Search Result", "No matching employee found.")
            return

        self.display_data(result)
        self.status_label.config(text=f"Found {len(result)} matching employee(s).")

    # =========================
    # FILTER BY SALARY
    # =========================
    def filter_salary(self):
        if self.system.df.empty:
            messagebox.showwarning("No Data", "No employee data available.")
            return

        salary_text = self.salary_entry.get().strip()
        if not salary_text:
            messagebox.showwarning("Threshold", "Please enter a salary threshold.")
            return

        try:
            threshold = float(salary_text)
        except ValueError:
            messagebox.showerror("Invalid Input", "Please enter a valid numeric salary threshold.")
            return

        df = self.system.df.copy()
        df["Salary"] = pd.to_numeric(df["Salary"], errors="coerce")
        result = df[df["Salary"] > threshold]

        if result.empty:
            messagebox.showinfo("No Result", f"No employees found with salary > {threshold}")
            return

        self.display_data(result)
        self.status_label.config(text=f"Showing employees with salary > {threshold}")

    # =========================
    # FILTER BY DEPARTMENT
    # =========================
    def filter_department(self):
        if self.system.df.empty:
            messagebox.showwarning("No Data", "No employee data available.")
            return

        dept = self.dept_var.get().strip()
        if not dept:
            messagebox.showwarning("Department", "Please select a department.")
            return

        df = self.system.df.copy()
        result = df[
            df["Department"].astype(str).str.strip().str.lower() == dept.lower()
        ]

        if result.empty:
            messagebox.showinfo("No Result", f"No employees found in department '{dept}'.")
            return

        self.display_data(result)
        self.status_label.config(text=f"Showing employees from department: {dept}")

    # =========================
    # FILTER BY AGE
    # =========================
    def filter_age(self):
        if self.system.df.empty:
            messagebox.showwarning("No Data", "No employee data available.")
            return

        age_text = self.age_entry.get().strip()
        operator = self.age_operator_var.get().strip()

        if not age_text:
            messagebox.showwarning("Age Filter", "Please enter an age value.")
            return

        try:
            age_value = int(age_text)
        except ValueError:
            messagebox.showerror("Invalid Age", "Please enter a valid integer age.")
            return

        df = self.system.df.copy()
        df["Age"] = pd.to_numeric(df["Age"], errors="coerce")

        if operator == ">":
            result = df[df["Age"] > age_value]
        elif operator == "<":
            result = df[df["Age"] < age_value]
        elif operator == "=":
            result = df[df["Age"] == age_value]
        else:
            messagebox.showerror("Invalid Operator", "Please select a valid age operator.")
            return

        if result.empty:
            messagebox.showinfo("No Result", f"No employees found with Age {operator} {age_value}")
            return

        self.display_data(result)
        self.status_label.config(text=f"Showing employees with Age {operator} {age_value}")

    # =========================
    # SORT DATA
    # =========================
    def sort_data(self):
        if self.current_view_df.empty:
            messagebox.showwarning("No Data", "No data available to sort.")
            return

        column = self.sort_var.get()
        df = self.current_view_df.copy()

        if column in ["Salary", "Age"]:
            df[column] = pd.to_numeric(df[column], errors="coerce")

        df = df.sort_values(by=column, ascending=True)
        self.display_data(df)
        self.status_label.config(text=f"Data sorted by {column}.")

    # =========================
    # RESET FILTERS
    # =========================
    def reset_filters(self):
        self.search_entry.delete(0, tk.END)
        self.salary_entry.delete(0, tk.END)
        self.age_entry.delete(0, tk.END)
        self.dept_var.set("")
        self.age_operator_var.set(">")
        self.display_data(self.system.df)
        self.load_departments()
        self.status_label.config(text="Filters cleared. Showing all employee records.")

    # =========================
    # EXPORT CURRENT VIEW TO CSV
    # =========================
    def export_csv(self):
        if self.current_view_df.empty:
            messagebox.showwarning("No Data", "No data available to export.")
            return

        file_path = filedialog.asksaveasfilename(
            title="Save Result CSV",
            defaultextension=".csv",
            filetypes=[("CSV Files", "*.csv")]
        )
        if not file_path:
            return

        try:
            self.current_view_df.to_csv(file_path, index=False)
            messagebox.showinfo("Export Successful", "Data exported successfully.")
            self.status_label.config(text="Result exported successfully.")
        except Exception as e:
            messagebox.showerror("Export Error", f"Could not export data.\n{e}")

# =========================================================
# REPORTS WINDOW
# =========================================================
class ReportsWindow:
    def __init__(self, parent, system):
        self.system = system

        self.window = tk.Toplevel(parent)
        self.window.title("Reports")
        self.window.geometry("700x500")
        self.window.configure(bg="#f4f6f7")

        tk.Label(
            self.window,
            text="Employee Reports",
            font=("Arial", 22, "bold"),
            bg="#f4f6f7",
            fg="#1f3b4d"
        ).pack(pady=10)

        btn_frame = tk.Frame(self.window, bg="#f4f6f7")
        btn_frame.pack(pady=10)

        tk.Button(btn_frame, text="Average Salary", width=18, bg="#3498db", fg="white",
                  font=("Arial", 11, "bold"), command=self.show_average_salary).grid(row=0, column=0, padx=8, pady=8)

        tk.Button(btn_frame, text="Highest Salary", width=18, bg="#e67e22", fg="white",
                  font=("Arial", 11, "bold"), command=self.show_highest_salary).grid(row=0, column=1, padx=8, pady=8)

        tk.Button(btn_frame, text="Department Count", width=18, bg="#8e44ad", fg="white",
                  font=("Arial", 11, "bold"), command=self.show_department_count).grid(row=1, column=0, padx=8, pady=8)

        tk.Button(btn_frame, text="Summary Report", width=18, bg="#27ae60", fg="white",
                  font=("Arial", 11, "bold"), command=self.show_summary_report).grid(row=1, column=1, padx=8, pady=8)

        self.text = tk.Text(self.window, font=("Arial", 11), wrap="word")
        self.text.pack(fill="both", expand=True, padx=15, pady=15)

    def set_text(self, content):
        self.text.delete("1.0", tk.END)
        self.text.insert(tk.END, content)

    def show_average_salary(self):
        if self.system.df.empty:
            self.set_text("No employee data available.")
            return
        avg = self.system.get_average_salary()
        self.set_text(f"Average Salary Report\n\nAverage Salary = {avg:.2f}")

    def show_highest_salary(self):
        if self.system.df.empty:
            self.set_text("No employee data available.")
            return

        max_salary = self.system.get_highest_salary()
        emp = self.system.df[self.system.df["Salary"].astype(float) == max_salary].iloc[0]

        content = (
            "Highest Salary Report\n\n"
            f"Highest Salary: {max_salary:.2f}\n"
            f"Employee Name: {emp['Name']}\n"
            f"Department: {emp['Department']}\n"
            f"City: {emp['City']}\n"
        )
        self.set_text(content)

    def show_department_count(self):
        if self.system.df.empty:
            self.set_text("No employee data available.")
            return

        dept_count = self.system.df["Department"].value_counts()
        content = "Department Count Report\n\n"
        for dept, count in dept_count.items():
            content += f"{dept}: {count}\n"

        self.set_text(content)

    def show_summary_report(self):
        if self.system.df.empty:
            self.set_text("No employee data available.")
            return

        total_emp = self.system.get_total_employees()
        avg_salary = self.system.get_average_salary()
        max_salary = self.system.get_highest_salary()
        total_dept = self.system.get_total_departments()

        dept_count = self.system.df["Department"].value_counts()

        content = "Employee Summary Report\n\n"
        content += f"Total Employees: {total_emp}\n"
        content += f"Average Salary: {avg_salary:.2f}\n"
        content += f"Highest Salary: {max_salary:.2f}\n"
        content += f"Total Departments: {total_dept}\n\n"
        content += "Department-wise Employee Count:\n"

        for dept, count in dept_count.items():
            content += f"- {dept}: {count}\n"

        self.set_text(content)


# =========================================================
# GRAPHS WINDOW
# =========================================================
class GraphsWindow:
    def __init__(self, parent, system):
        self.system = system

        self.window = tk.Toplevel(parent)
        self.window.title("Graphs")
        self.window.geometry("500x300")
        self.window.configure(bg="#f4f6f7")

        tk.Label(
            self.window,
            text="Employee Graphs",
            font=("Arial", 22, "bold"),
            bg="#f4f6f7",
            fg="#1f3b4d"
        ).pack(pady=15)

        tk.Button(
            self.window,
            text="Department Average Salary Graph",
            width=28,
            bg="#3498db",
            fg="white",
            font=("Arial", 12, "bold"),
            command=self.show_department_salary_graph
        ).pack(pady=15)

        tk.Button(
            self.window,
            text="Department Employee Count Graph",
            width=28,
            bg="#8e44ad",
            fg="white",
            font=("Arial", 12, "bold"),
            command=self.show_department_count_graph
        ).pack(pady=15)

    def show_department_salary_graph(self):
        if self.system.df.empty:
            messagebox.showwarning("No Data", "No employee data available.")
            return

        dept_salary = self.system.df.groupby("Department")["Salary"].mean().sort_values()

        plt.figure(figsize=(9, 5))
        plt.bar(dept_salary.index, dept_salary.values)
        plt.title("Average Salary by Department")
        plt.xlabel("Department")
        plt.ylabel("Average Salary")
        plt.xticks(rotation=30)
        plt.tight_layout()
        plt.show()

    def show_department_count_graph(self):
        if self.system.df.empty:
            messagebox.showwarning("No Data", "No employee data available.")
            return

        dept_count = self.system.df["Department"].value_counts()

        plt.figure(figsize=(9, 5))
        plt.bar(dept_count.index, dept_count.values)
        plt.title("Employee Count by Department")
        plt.xlabel("Department")
        plt.ylabel("Employee Count")
        plt.xticks(rotation=30)
        plt.tight_layout()
        plt.show()


# =========================================================
# RUN APP
# =========================================================
if __name__ == "__main__":
    EmployeeSystem()