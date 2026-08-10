import tkinter as tk
from tkinter import ttk, filedialog, messagebox
import pandas as pd
import os
from datetime import datetime
from matplotlib.figure import Figure
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg

from app.widgets.animated import ScrollableFrame, AnimatedButton
from app.widgets.header import Header

class ReportsPage:
    def __init__(self, parent, app):
        self.parent = parent
        self.app = app
        self.theme = app.theme
        self.build()

    def build(self):
        Header(
            self.parent,
            self.theme,
            "Reports",
            "Management summaries, department analysis and downloadable reports"
        )

        body = ScrollableFrame(
            self.parent,
            self.theme
        )
        body.pack(
            fill="both",
            expand=True,
            padx=18,
            pady=(0, 10)
        )

        # ============================================================
        # REPORT ACTION BAR
        # ============================================================

        action_card = tk.Frame(
            body.inner,
            bg=self.theme["surface"],
            highlightthickness=1,
            highlightbackground=self.theme["border"]
        )
        action_card.pack(
            fill="x",
            padx=10,
            pady=(8, 6)
        )

        tk.Label(
            action_card,
            text="Generate & Download",
            bg=self.theme["surface"],
            fg=self.theme["text"],
            font=("Segoe UI", 13, "bold")
        ).pack(
            anchor="w",
            padx=16,
            pady=(12, 2)
        )

        tk.Label(
            action_card,
            text="Generate a report, preview it below, then download the report you need.",
            bg=self.theme["surface"],
            fg=self.theme["muted"],
            font=("Segoe UI", 8)
        ).pack(
            anchor="w",
            padx=16,
            pady=(0, 10)
        )

        # Report generation buttons
        generate_row = tk.Frame(
            action_card,
            bg=self.theme["surface"]
        )
        generate_row.pack(
            fill="x",
            padx=12,
            pady=(0, 8)
        )

        for label, command in [
            ("Executive Summary", self.summary),
            ("Department Report", self.department_report),
            ("Top Salaries", self.salary_report),
        ]:
            AnimatedButton(
                generate_row,
                self.theme["primary"],
                self.theme["primary2"],
                text=label,
                command=command,
                fg="white",
                font=("Segoe UI", 9, "bold"),
                cursor="hand2"
            ).pack(
                side="left",
                padx=4,
                ipadx=10,
                ipady=7
            )

        # Download buttons
        download_row = tk.Frame(
            action_card,
            bg=self.theme["surface"]
        )
        download_row.pack(
            fill="x",
            padx=12,
            pady=(0, 12)
        )

        for label, report_type in [
            ("Download Summary", "summary"),
            ("Download Department", "department"),
            ("Download Salaries", "salary"),
            ("Download Current Report", "current"),
        ]:
            AnimatedButton(
                download_row,
                self.theme["success"],
                self.theme["success"],
                text=label,
                command=lambda r=report_type: self.download_report(r),
                fg="white",
                font=("Segoe UI", 8, "bold"),
                cursor="hand2"
            ).pack(
                side="left",
                padx=4,
                ipadx=8,
                ipady=6
            )

        # ============================================================
        # REPORT PREVIEW
        # ============================================================

        preview_card = tk.Frame(
            body.inner,
            bg=self.theme["surface"],
            highlightthickness=1,
            highlightbackground=self.theme["border"]
        )
        preview_card.pack(
            fill="both",
            expand=True,
            padx=10,
            pady=(4, 10)
        )

        tk.Label(
            preview_card,
            text="Report Preview",
            bg=self.theme["surface"],
            fg=self.theme["text"],
            font=("Segoe UI", 12, "bold")
        ).pack(
            anchor="w",
            padx=16,
            pady=(12, 6)
        )

        text_area = tk.Frame(
            preview_card,
            bg=self.theme["surface"]
        )
        text_area.pack(
            fill="both",
            expand=True,
            padx=10,
            pady=(0, 10)
        )

        self.text = tk.Text(
            text_area,
            height=28,
            bg=self.theme["surface"],
            fg=self.theme["text"],
            insertbackground=self.theme["text"],
            bd=0,
            font=("Consolas", 10),
            wrap="word"
        )

        report_scroll = ttk.Scrollbar(
            text_area,
            orient="vertical",
            command=self.text.yview
        )

        self.text.configure(
            yscrollcommand=report_scroll.set
        )

        self.text.pack(
            side="left",
            fill="both",
            expand=True
        )

        report_scroll.pack(
            side="right",
            fill="y"
        )

        self.summary()

    def download_report(self, report_type):
        """Download an individual report without changing report-generation logic."""
        if self.app.store.df.empty:
            messagebox.showwarning(
                "No Data",
                "No employee data is currently loaded."
            )
            return

        if report_type == "summary":
            self.summary()
            default_name = "employee360_executive_summary.txt"

        elif report_type == "department":
            self.department_report()
            default_name = "employee360_department_report.txt"

        elif report_type == "salary":
            self.salary_report()
            default_name = "employee360_top_salary_report.txt"

        elif report_type == "current":
            default_name = "employee360_current_report.txt"

        else:
            return

        content = self.text.get(
            "1.0",
            tk.END
        ).strip()

        if not content:
            messagebox.showwarning(
                "No Report",
                "There is no report content to download."
            )
            return

        path = filedialog.asksaveasfilename(
            title="Download Report",
            defaultextension=".txt",
            initialfile=default_name,
            filetypes=[
                ("Text Report", "*.txt"),
                ("All Files", "*.*")
            ]
        )

        if not path:
            return

        try:
            with open(
                path,
                "w",
                encoding="utf-8"
            ) as file:
                file.write(content)

            self.app.log(
                "REPORT DOWNLOAD",
                f"Downloaded report: {default_name}"
            )

            messagebox.showinfo(
                "Download Complete",
                f"Report downloaded successfully.\n\n{path}"
            )

        except Exception as exc:
            messagebox.showerror(
                "Download Error",
                f"Could not download the report.\n\n{exc}"
            )

    def set_text(self, value):
        self.text.delete("1.0", tk.END)
        self.text.insert("1.0", value)

    def summary(self):
        df = self.app.store.df.copy()
        if df.empty:
            self.set_text("No CSV data loaded.")
            return
        salary = pd.to_numeric(df["Salary"], errors="coerce")
        self.set_text(
            "EMPLOYEE 360 - EXECUTIVE SUMMARY\n"
            + "=" * 65 + "\n\n"
            f"Generated: {datetime.now():%d-%m-%Y %H:%M:%S}\n"
            f"CSV Source: {self.app.store.file_path or 'Not saved'}\n\n"
            f"Total Employees : {len(df)}\n"
            f"Active          : {(df['Status'] == 'Active').sum()}\n"
            f"On Leave        : {(df['Status'] == 'On Leave').sum()}\n"
            f"Departments     : {df['Department'].nunique()}\n"
            f"Average Salary  : ₹{salary.mean():,.2f}\n"
            f"Highest Salary  : ₹{salary.max():,.2f}\n"
            f"Average Age     : {pd.to_numeric(df['Age']).mean():.1f}\n"
        )

    def department_report(self):
        df = self.app.store.df.copy()
        if df.empty:
            return
        df["Salary"] = pd.to_numeric(df["Salary"], errors="coerce")
        g = df.groupby("Department").agg(
            Employees=("EmployeeID", "count"),
            AverageSalary=("Salary", "mean"),
            AverageAge=("Age", "mean")
        ).sort_values("Employees", ascending=False)

        text = "DEPARTMENT REPORT\n" + "=" * 65 + "\n\n"
        for dept, row in g.iterrows():
            text += (
                f"{dept}\n"
                f"  Employees      : {int(row['Employees'])}\n"
                f"  Average Salary : ₹{row['AverageSalary']:,.2f}\n"
                f"  Average Age    : {row['AverageAge']:.1f}\n\n"
            )
        self.set_text(text)

    def salary_report(self):
        df = self.app.store.df.copy()
        if df.empty:
            return
        df["Salary"] = pd.to_numeric(df["Salary"], errors="coerce")
        top = df.nlargest(10, "Salary")
        text = "TOP SALARY REPORT\n" + "=" * 65 + "\n\n"
        for i, (_, r) in enumerate(top.iterrows(), 1):
            text += (
                f"{i:>2}. {str(r['Name']):<20} "
                f"{str(r['Department']):<15} "
                f"₹{float(r['Salary']):,.0f}\n"
            )
        self.set_text(text)

    def export(self):
        if self.app.store.df.empty:
            return
        path = filedialog.asksaveasfilename(
            defaultextension=".csv",
            filetypes=[("CSV Files", "*.csv")]
        )
        if path:
            self.app.store.df.to_csv(path, index=False)
            self.app.log("EXPORT", "Exported complete employee dataset.")
            messagebox.showinfo("Export", "CSV exported successfully.")