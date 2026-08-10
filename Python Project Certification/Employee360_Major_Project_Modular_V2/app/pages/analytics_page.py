import tkinter as tk
from tkinter import ttk, filedialog, messagebox
import pandas as pd
import os
from datetime import datetime
from matplotlib.figure import Figure
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg

from app.widgets.animated import ScrollableFrame
from app.widgets.header import Header

class AnalyticsPage:
    def __init__(self, parent, app):
        self.parent = parent
        self.app = app
        self.theme = app.theme
        self.build()

    def build(self):
        Header(
            self.parent, self.theme, "Advanced Analytics",
            "Interactive workforce charts and distribution analysis"
        )

        body = ScrollableFrame(self.parent, self.theme)
        body.pack(fill="both", expand=True, padx=18, pady=(0, 10))

        controls = tk.Frame(
            body.inner, bg=self.theme["surface"],
            highlightthickness=1, highlightbackground=self.theme["border"]
        )
        controls.pack(fill="x", padx=10, pady=8)

        tk.Label(
            controls, text="Visualization",
            bg=self.theme["surface"], fg=self.theme["text"],
            font=("Segoe UI", 9, "bold")
        ).pack(side="left", padx=12, pady=12)

        self.chart_var = tk.StringVar(value="Salary by Department")
        combo = ttk.Combobox(
            controls, textvariable=self.chart_var, state="readonly",
            values=[
                "Salary by Department",
                "Employees by Department",
                "Age Distribution",
                "Performance Distribution",
                "Status Distribution",
                "Gender Distribution"
            ], width=30
        )
        combo.pack(side="left")
        combo.bind("<<ComboboxSelected>>", lambda e: self.draw())

        self.area = tk.Frame(
            body.inner, bg=self.theme["surface"],
            highlightthickness=1, highlightbackground=self.theme["border"],
            height=560
        )
        self.area.pack(fill="both", expand=True, padx=10, pady=8)

        self.draw()

    def draw(self):
        for child in self.area.winfo_children():
            child.destroy()

        df = self.app.store.df.copy()
        if df.empty:
            tk.Label(
                self.area, text="Import a CSV to display analytics.",
                bg=self.theme["surface"], fg=self.theme["muted"],
                font=("Segoe UI", 12)
            ).pack(expand=True)
            return

        df["Salary"] = pd.to_numeric(df["Salary"], errors="coerce")
        df["Age"] = pd.to_numeric(df["Age"], errors="coerce")

        fig = Figure(figsize=(9, 5), dpi=95)
        ax = fig.add_subplot(111)
        fig.patch.set_facecolor(self.theme["surface"])
        ax.set_facecolor(self.theme["surface"])

        choice = self.chart_var.get()

        if choice == "Salary by Department":
            data = df.groupby("Department")["Salary"].mean().sort_values()
            ax.bar(data.index.astype(str), data.values)
            ax.set_ylabel("Average Salary (₹)")
        elif choice == "Employees by Department":
            data = df["Department"].value_counts()
            ax.bar(data.index.astype(str), data.values)
            ax.set_ylabel("Employees")
        elif choice == "Age Distribution":
            ax.hist(df["Age"].dropna(), bins=10, edgecolor="white")
            ax.set_xlabel("Age")
            ax.set_ylabel("Employees")
        elif choice == "Performance Distribution":
            data = df["Performance"].value_counts()
            ax.bar(data.index.astype(str), data.values)
            ax.set_ylabel("Employees")
            ax.tick_params(axis="x", rotation=20)
        elif choice == "Status Distribution":
            data = df["Status"].value_counts()
            ax.bar(data.index.astype(str), data.values)
            ax.set_ylabel("Employees")
        else:
            data = df["Gender"].value_counts()
            ax.bar(data.index.astype(str), data.values)
            ax.set_ylabel("Employees")

        ax.set_title(choice, color=self.theme["text"], fontsize=13)
        ax.tick_params(colors=self.theme["muted"])
        for spine in ax.spines.values():
            spine.set_visible(False)

        fig.tight_layout()
        canvas = FigureCanvasTkAgg(fig, self.area)
        canvas.draw()
        canvas.get_tk_widget().pack(fill="both", expand=True, padx=10, pady=10)