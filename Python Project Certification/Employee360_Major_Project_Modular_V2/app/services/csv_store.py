import tkinter as tk
from tkinter import ttk, filedialog, messagebox
import pandas as pd
import os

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

class CSVStore:
    """Data layer: CSV only. The user can import any compatible CSV."""

    def __init__(self):
        self.file_path = None
        self.df = pd.DataFrame(columns=ALL_COLUMNS)

    def make_sample(self):
        self.df = pd.DataFrame(SAMPLE_DATA, columns=ALL_COLUMNS)
        self.file_path = DEFAULT_CSV

    def normalize(self, df):
        df = df.copy()

        # Accept the original project's six required columns.
        missing_base = [c for c in BASE_COLUMNS if c not in df.columns]
        if missing_base:
            raise ValueError(
                "CSV is missing required columns: " + ", ".join(missing_base)
            )

        defaults = {
            "Gender": "Other",
            "Email": "",
            "Phone": "",
            "JoinDate": "",
            "Status": "Active",
            "Performance": "Good",
        }

        for col, default in defaults.items():
            if col not in df.columns:
                df[col] = default

        df = df[ALL_COLUMNS].copy()

        df["EmployeeID"] = pd.to_numeric(
            df["EmployeeID"], errors="coerce"
        )
        df["Salary"] = pd.to_numeric(
            df["Salary"], errors="coerce"
        )
        df["Age"] = pd.to_numeric(
            df["Age"], errors="coerce"
        )

        df = df.dropna(subset=["EmployeeID", "Salary", "Age"]).copy()
        df["EmployeeID"] = df["EmployeeID"].astype(int)
        df["Age"] = df["Age"].astype(int)

        for col in ["Name", "Department", "City", "Gender", "Email",
                    "Phone", "JoinDate", "Status", "Performance"]:
            df[col] = df[col].fillna("").astype(str).str.strip()

        return df.reset_index(drop=True)

    def load_csv(self, path):
        df = pd.read_csv(path)
        self.df = self.normalize(df)
        self.file_path = path
        return self.df

    def save_csv(self, path=None):
        path = path or self.file_path
        if not path:
            path = filedialog.asksaveasfilename(
                title="Save Employee CSV",
                defaultextension=".csv",
                filetypes=[("CSV Files", "*.csv")]
            )
        if not path:
            return False
        self.df.to_csv(path, index=False)
        self.file_path = path
        return True

    def import_path(self, path):
        return self.load_csv(path)

    def add(self, row):
        if int(row["EmployeeID"]) in self.df["EmployeeID"].tolist():
            raise ValueError("Employee ID already exists.")
        self.df = pd.concat(
            [self.df, pd.DataFrame([row])], ignore_index=True
        )

    def update(self, old_id, row):
        new_id = int(row["EmployeeID"])
        ids = self.df["EmployeeID"].astype(int)
        if new_id != int(old_id) and new_id in ids.tolist():
            raise ValueError("The new Employee ID already exists.")

        idx = self.df.index[ids == int(old_id)]
        if len(idx) == 0:
            raise ValueError("Selected employee was not found.")

        for col in ALL_COLUMNS:
            self.df.loc[idx[0], col] = row[col]

    def delete(self, emp_id):
        self.df = self.df[
            self.df["EmployeeID"].astype(int) != int(emp_id)
        ].reset_index(drop=True)