import tkinter as tk
from tkinter import ttk, filedialog, messagebox
import pandas as pd
import os
from datetime import datetime
from matplotlib.figure import Figure
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg

from app.widgets.animated import AnimatedButton, AnimatedKPI, ScrollableFrame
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

class DashboardPage:
    def __init__(self, parent, app):
        self.parent = parent
        self.app = app
        self.theme = app.theme
        self.build()

    def build(self):
        Header(
            self.parent, self.theme, "Dashboard",
            "Live workforce overview • Dynamic KPIs • Management insights",
            self.refresh
        )

        # Whole dashboard is scrollable on smaller screens.
        scroll = ScrollableFrame(self.parent, self.theme)
        scroll.pack(fill="both", expand=True, padx=24, pady=(0, 14))
        body = scroll.inner

        top_actions = tk.Frame(body, bg=self.theme["bg"])
        top_actions.pack(fill="x", padx=10, pady=(2, 8))

        AnimatedButton(
            top_actions, self.theme["primary"], self.theme["primary2"],
            text="＋ Import Your CSV",
            command=self.import_csv,
            fg="white", font=("Segoe UI", 9, "bold"), cursor="hand2"
        ).pack(side="left", ipadx=12, ipady=7)

        AnimatedButton(
            top_actions, self.theme["surface2"], self.theme["primary"],
            text="Save Current CSV",
            command=self.save_csv,
            fg=self.theme["text"], font=("Segoe UI", 9, "bold"),
            cursor="hand2"
        ).pack(side="left", padx=8, ipadx=12, ipady=7)

        file_name = (
            os.path.basename(self.app.store.file_path)
            if self.app.store.file_path else "No CSV loaded"
        )
        tk.Label(
            top_actions, text=f"Source: {file_name}",
            bg=self.theme["bg"], fg=self.theme["muted"],
            font=("Segoe UI", 9)
        ).pack(side="right", padx=8)

        df = self.app.store.df.copy()

        cards = tk.Frame(body, bg=self.theme["bg"])
        cards.pack(fill="x", padx=10, pady=(8, 14))
        for i in range(4):
            cards.grid_columnconfigure(i, weight=1)

        if df.empty:
            avg = high = active = 0
        else:
            salary = pd.to_numeric(df["Salary"], errors="coerce")
            avg = salary.mean()
            high = salary.max()
            active = (df["Status"].str.lower() == "active").sum()

        values = [
            ("Total Employees", len(df), self.theme["primary"], "", 0),
            ("Average Salary", avg, self.theme["success"], "₹", 0),
            ("Highest Salary", high, self.theme["warning"], "₹", 0),
            ("Active Employees", active, "#8b5cf6", "", 0),
        ]

        for i, (title, value, accent, prefix, decimals) in enumerate(values):
            card = AnimatedKPI(cards, self.theme, title, accent)
            card.grid(row=0, column=i, sticky="ew", padx=5)
            card.animate(value, prefix, decimals)

        panels = tk.Frame(body, bg=self.theme["bg"])
        panels.pack(fill="both", expand=True, padx=10, pady=(0, 8))

        chart_panel = tk.Frame(
            panels, bg=self.theme["surface"],
            highlightthickness=1, highlightbackground=self.theme["border"]
        )
        chart_panel.pack(side="left", fill="both", expand=True, padx=(0, 6))

        tk.Label(
            chart_panel, text="Workforce by Department",
            bg=self.theme["surface"], fg=self.theme["text"],
            font=("Segoe UI", 13, "bold")
        ).pack(anchor="w", padx=18, pady=(15, 4))

        self.draw_chart(chart_panel, df)

        insight = tk.Frame(
            panels, bg=self.theme["surface"],
            highlightthickness=1, highlightbackground=self.theme["border"],
            width=340
        )
        insight.pack(side="right", fill="y", padx=(6, 0))
        insight.pack_propagate(False)

        tk.Label(
            insight, text="Live Insights", bg=self.theme["surface"],
            fg=self.theme["text"], font=("Segoe UI", 13, "bold")
        ).pack(anchor="w", padx=18, pady=(15, 8))

        if df.empty:
            items = ["No CSV data loaded yet."]
        else:
            dept = df["Department"].value_counts()
            salary = pd.to_numeric(df["Salary"], errors="coerce")
            top = df.loc[salary.idxmax()]
            items = [
                f"• Largest department: {dept.index[0]} ({dept.iloc[0]})",
                f"• Average age: {pd.to_numeric(df['Age']).mean():.1f} years",
                f"• Excellent performers: {(df['Performance'] == 'Excellent').sum()}",
                f"• Employees on leave: {(df['Status'] == 'On Leave').sum()}",
                f"• Highest paid: {top['Name']} (₹{float(top['Salary']):,.0f})"
            ]

        for text in items:
            tk.Label(
                insight, text=text, bg=self.theme["surface"],
                fg=self.theme["text"], justify="left", anchor="w",
                wraplength=295, font=("Segoe UI", 9)
            ).pack(fill="x", padx=18, pady=7)

    def draw_chart(self, parent, df):
        area = tk.Frame(parent, bg=self.theme["surface"], height=360)
        area.pack(fill="both", expand=True, padx=8, pady=5)

        fig = Figure(figsize=(7, 4), dpi=90)
        ax = fig.add_subplot(111)
        fig.patch.set_facecolor(self.theme["surface"])
        ax.set_facecolor(self.theme["surface"])

        if df.empty:
            ax.text(
                .5, .5, "Import a CSV to display analytics",
                ha="center", va="center", color=self.theme["muted"]
            )
            ax.axis("off")
        else:
            data = df["Department"].value_counts()
            ax.bar(data.index.astype(str), data.values)
            ax.set_ylabel("Employees", color=self.theme["muted"])
            ax.tick_params(axis="x", rotation=25, colors=self.theme["muted"])
            ax.tick_params(axis="y", colors=self.theme["muted"])
            for spine in ax.spines.values():
                spine.set_visible(False)

        fig.tight_layout()
        canvas = FigureCanvasTkAgg(fig, area)
        canvas.draw()
        canvas.get_tk_widget().pack(fill="both", expand=True)

    def import_csv(self):
        if self.app.import_csv_dialog():
            self.refresh()

    def save_csv(self):
        if self.app.save():
            messagebox.showinfo("Saved", "CSV saved successfully.")

    def refresh(self):
        for child in self.parent.winfo_children():
            child.destroy()
        DashboardPage(self.parent, self.app)