import tkinter as tk
from tkinter import ttk, filedialog, messagebox
import pandas as pd
import os
from datetime import datetime
from matplotlib.figure import Figure
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg

from app.widgets.animated import AnimatedButton, ScrollableFrame
from app.widgets.header import Header

APP_TITLE = "Employee 360 - Workforce Management & Analytics"

BASE_COLUMNS = ["EmployeeID", "Name", "Department", "Salary", "Age", "City"]
EXTRA_COLUMNS = [
    "Gender", "Email", "Phone", "JoinDate", "Status", "Performance"
]
ALL_COLUMNS = BASE_COLUMNS + EXTRA_COLUMNS
DEFAULT_CSV = "employees.csv"

SAMPLE_DATA = [
    [101, "Aman", "HR", 40000, 25, "Delhi", "Male", "aman@example.com", "9876500001", "2024-01-15", "Active", "Good"],
    [102, "Riya", "IT", 60000, 28, "Mumbai", "Female", "riya@example.com", "9876500002", "2023-06-20", "Active", "Excellent"],
    [103, "Karan", "Finance", 55000, 30, "Chandigarh", "Male", "karan@example.com", "9876500003", "2022-09-10", "Active", "Good"],
    [104, "Simran", "IT", 70000, 27, "Amritsar", "Female", "simran@example.com", "9876500004", "2024-03-05", "Active", "Excellent"],
    [105, "Rahul", "HR", 45000, 29, "Ludhiana", "Male", "rahul@example.com", "9876500005", "2023-11-12", "Active", "Average"],
    [106, "Neha", "Marketing", 52000, 26, "Jaipur", "Female", "neha@example.com", "9876500006", "2024-05-18", "Active", "Good"],
]

LIGHT = {
    "bg": "#f4f7fb", "surface": "#ffffff", "surface2": "#edf2f7",
    "text": "#17202a", "muted": "#687585", "primary": "#2563eb",
    "primary2": "#1d4ed8", "success": "#16a34a", "warning": "#d97706",
    "danger": "#dc2626", "border": "#d8e1eb", "sidebar": "#101827",
    "sidebar2": "#1b2638", "sidebar_text": "#e7edf5"
}

DARK = {
    "bg": "#0b1220", "surface": "#121c2d", "surface2": "#1b2739",
    "text": "#f8fafc", "muted": "#9eacbd", "primary": "#60a5fa",
    "primary2": "#3b82f6", "success": "#4ade80", "warning": "#fbbf24",
    "danger": "#f87171", "border": "#304056", "sidebar": "#050b15",
    "sidebar2": "#111b2c", "sidebar_text": "#e5edf8"
}

class EmployeePage:
    def __init__(self, parent, app):
        self.parent = parent
        self.app = app
        self.theme = app.theme
        self.selected_id = None
        self.entries = {}
        self.build()

    def build(self):
        Header(
            self.parent, self.theme, "Employee Management",
            "Add, edit, delete, import and export employee records"
        )

        main = tk.Frame(self.parent, bg=self.theme["bg"])
        main.pack(fill="both", expand=True, padx=25, pady=10)

        # LEFT: vertically scrollable form.
        left = ScrollableFrame(main, self.theme, width=365)
        left.pack(side="left", fill="y", padx=(0, 10))
        left.configure(width=365)

        form = tk.Frame(
            left.inner, bg=self.theme["surface"],
            highlightthickness=1, highlightbackground=self.theme["border"]
        )
        form.pack(fill="x", padx=4, pady=4)

        tk.Label(
            form, text="Employee Details", bg=self.theme["surface"],
            fg=self.theme["text"], font=("Segoe UI", 13, "bold")
        ).pack(anchor="w", padx=18, pady=(15, 12))

        fields = [
            ("Employee ID", "EmployeeID"),
            ("Name", "Name"),
            ("Department", "Department"),
            ("Salary", "Salary"),
            ("Age", "Age"),
            ("City", "City"),
            ("Gender", "Gender"),
            ("Email", "Email"),
            ("Phone", "Phone"),
            ("Join Date", "JoinDate")
        ]

        for label, key in fields:
            tk.Label(
                form, text=label, bg=self.theme["surface"],
                fg=self.theme["muted"], font=("Segoe UI", 8, "bold")
            ).pack(anchor="w", padx=18, pady=(5, 2))
            e = ttk.Entry(form)
            e.pack(fill="x", padx=18, ipady=5)
            self.entries[key] = e

        for label, key, values in [
            ("Status", "Status", ["Active", "On Leave", "Inactive"]),
            ("Performance", "Performance",
             ["Excellent", "Good", "Average", "Needs Improvement"])
        ]:
            tk.Label(
                form, text=label, bg=self.theme["surface"],
                fg=self.theme["muted"], font=("Segoe UI", 8, "bold")
            ).pack(anchor="w", padx=18, pady=(5, 2))
            c = ttk.Combobox(form, values=values, state="readonly")
            c.set(values[0])
            c.pack(fill="x", padx=18, ipady=4)
            self.entries[key] = c

        actions = tk.Frame(form, bg=self.theme["surface"])
        actions.pack(fill="x", padx=15, pady=16)

        for text, color, cmd in [
            ("Add", self.theme["success"], self.add),
            ("Update", self.theme["warning"], self.update),
            ("Delete", self.theme["danger"], self.delete)
        ]:
            AnimatedButton(
                actions, color, color,
                text=text, command=cmd, fg="white",
                font=("Segoe UI", 8, "bold"), cursor="hand2"
            ).pack(fill="x", pady=3, ipady=7)

        AnimatedButton(
            actions, self.theme["surface2"], self.theme["primary"],
            text="Clear Fields", command=self.clear,
            fg=self.theme["text"], font=("Segoe UI", 8, "bold"),
            cursor="hand2"
        ).pack(fill="x", pady=3, ipady=7)

        # RIGHT: table with BOTH horizontal and vertical scrolling.
        right = tk.Frame(
            main, bg=self.theme["surface"],
            highlightthickness=1, highlightbackground=self.theme["border"]
        )
        right.pack(side="left", fill="both", expand=True)

        top = tk.Frame(right, bg=self.theme["surface"])
        top.pack(fill="x", padx=10, pady=8)

        AnimatedButton(
            top, self.theme["primary"], self.theme["primary2"],
            text="Import CSV", command=self.import_csv,
            fg="white", font=("Segoe UI", 8, "bold"), cursor="hand2"
        ).pack(side="left", ipadx=10, ipady=5)

        AnimatedButton(
            top, self.theme["surface2"], self.theme["primary"],
            text="Save CSV", command=self.save_csv,
            fg=self.theme["text"], font=("Segoe UI", 8, "bold"),
            cursor="hand2"
        ).pack(side="left", padx=5, ipadx=10, ipady=5)

        table = tk.Frame(right, bg=self.theme["surface"])
        table.pack(fill="both", expand=True, padx=8, pady=(0, 8))

        cols = ALL_COLUMNS
        self.tree = ttk.Treeview(
            table, columns=cols, show="headings", selectmode="browse"
        )
        widths = {
            "EmployeeID": 80, "Name": 130, "Department": 110,
            "Salary": 100, "Age": 60, "City": 110, "Gender": 80,
            "Email": 180, "Phone": 115, "JoinDate": 105,
            "Status": 95, "Performance": 130
        }
        for c in cols:
            self.tree.heading(c, text=c)
            self.tree.column(c, width=widths[c], anchor="center")

        sy = ttk.Scrollbar(table, orient="vertical", command=self.tree.yview)
        sx = ttk.Scrollbar(table, orient="horizontal", command=self.tree.xview)
        self.tree.configure(yscrollcommand=sy.set, xscrollcommand=sx.set)

        self.tree.grid(row=0, column=0, sticky="nsew")
        sy.grid(row=0, column=1, sticky="ns")
        sx.grid(row=1, column=0, sticky="ew")
        table.grid_rowconfigure(0, weight=1)
        table.grid_columnconfigure(0, weight=1)

        self.tree.bind("<<TreeviewSelect>>", self.select_row)
        self.refresh()

    def get_data(self):
        try:
            data = {k: self.entries[k].get().strip() for k in ALL_COLUMNS}
            data["EmployeeID"] = int(data["EmployeeID"])
            data["Salary"] = float(data["Salary"])
            data["Age"] = int(data["Age"])

            if not data["Name"] or not data["Department"] or not data["City"]:
                raise ValueError("Name, Department and City are required.")
            if data["Salary"] < 0:
                raise ValueError("Salary cannot be negative.")
            if not 1 <= data["Age"] <= 100:
                raise ValueError("Age must be between 1 and 100.")
            return data
        except ValueError as e:
            raise ValueError(str(e))

    def add(self):
        try:
            row = self.get_data()
            self.app.store.add(row)
            self.app.log("ADD", f"Added employee {row['Name']} (ID {row['EmployeeID']}).")
            self.refresh()
            self.clear()
        except Exception as e:
            messagebox.showerror("Unable to Add", str(e))

    def update(self):
        if self.selected_id is None:
            messagebox.showwarning("Select Employee", "Select a row first.")
            return
        try:
            row = self.get_data()
            self.app.store.update(self.selected_id, row)
            self.app.log("UPDATE", f"Updated employee {row['Name']} (ID {row['EmployeeID']}).")
            self.refresh()
            self.clear()
        except Exception as e:
            messagebox.showerror("Unable to Update", str(e))

    def delete(self):
        if self.selected_id is None:
            messagebox.showwarning("Select Employee", "Select a row first.")
            return
        if messagebox.askyesno("Confirm Delete", "Delete this employee?"):
            self.app.store.delete(self.selected_id)
            self.app.log("DELETE", f"Deleted employee ID {self.selected_id}.")
            self.refresh()
            self.clear()

    def clear(self):
        self.selected_id = None
        for key, widget in self.entries.items():
            if isinstance(widget, ttk.Combobox):
                widget.set(
                    "Active" if key == "Status"
                    else "Good" if key == "Performance"
                    else ""
                )
            else:
                widget.delete(0, tk.END)

    def select_row(self, _=None):
        selected = self.tree.selection()
        if not selected:
            return
        vals = self.tree.item(selected[0], "values")
        if not vals:
            return

        self.selected_id = int(vals[0])
        for i, key in enumerate(ALL_COLUMNS):
            widget = self.entries[key]
            if isinstance(widget, ttk.Combobox):
                widget.set(vals[i])
            else:
                widget.delete(0, tk.END)
                widget.insert(0, vals[i])

    def refresh(self):
        self.tree.delete(*self.tree.get_children())
        for _, row in self.app.store.df.iterrows():
            self.tree.insert("", "end", values=[row[c] for c in ALL_COLUMNS])

    def import_csv(self):
        if self.app.import_csv_dialog():
            self.refresh()

    def save_csv(self):
        if self.app.save():
            messagebox.showinfo("Saved", "CSV saved successfully.")