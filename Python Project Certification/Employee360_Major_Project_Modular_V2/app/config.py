import tkinter as tk
from tkinter import ttk, filedialog, messagebox
import pandas as pd
import os
from datetime import datetime
from matplotlib.figure import Figure
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg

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
    "bg": "#f3f6fa",
    "surface": "#ffffff",
    "surface2": "#edf2f7",
    "text": "#172033",
    "muted": "#7b8798",
    "primary": "#2563eb",
    "primary2": "#1d4ed8",
    "success": "#16a34a",
    "warning": "#d97706",
    "danger": "#b91c1c",
    "border": "#e3e8ef",
    "sidebar": "#0f1728",
    "sidebar2": "#1d2a3d",
    "sidebar_text": "#e7edf6",
    "sidebar_muted": "#8d9aae"
}

DARK = {
    "bg": "#0a111e",
    "surface": "#111b2b",
    "surface2": "#1a2638",
    "text": "#f7f9fc",
    "muted": "#9aa8bb",
    "primary": "#4f8cff",
    "primary2": "#3578ee",
    "success": "#3bc477",
    "warning": "#f2ad45",
    "danger": "#ef6666",
    "border": "#2b3a50",
    "sidebar": "#070d18",
    "sidebar2": "#1a273a",
    "sidebar_text": "#e9eef7",
    "sidebar_muted": "#8e9bb0"
}
