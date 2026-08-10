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

class SearchFilterPage:
    """
    Restored and expanded version of the original Search / Filter page.

    All active conditions are combined with AND logic:
        Search + Department + Salary + Age + Gender + Status + Performance + City
    """

    def __init__(self, parent, app):
        self.parent = parent
        self.app = app
        self.theme = app.theme
        self.current_view = app.store.df.copy()
        self.build()

    def build(self):
        Header(
            self.parent,
            self.theme,
            "Search & Advanced Filters",
            "Combine multiple conditions to get precise, optimized results"
        )

        # ============================================================
        # RESPONSIVE PAGE CONTAINER
        # ============================================================

        page = tk.Frame(
            self.parent,
            bg=self.theme["bg"]
        )
        page.pack(
            fill="both",
            expand=True,
            padx=20,
            pady=(0, 12)
        )

        # ============================================================
        # LEFT FILTER PANEL
        # ============================================================

        filter_shell = tk.Frame(
            page,
            bg=self.theme["surface"],
            highlightthickness=1,
            highlightbackground=self.theme["border"],
            width=365
        )
        filter_shell.pack(
            side="left",
            fill="y",
            padx=(0, 10)
        )
        filter_shell.pack_propagate(False)

        # Filter panel title
        filter_header = tk.Frame(
            filter_shell,
            bg=self.theme["surface"]
        )
        filter_header.pack(
            fill="x",
            padx=20,
            pady=(16, 10)
        )

        tk.Label(
            filter_header,
            text="Filter Builder",
            bg=self.theme["surface"],
            fg=self.theme["text"],
            font=("Segoe UI", 14, "bold")
        ).pack(anchor="w")

        tk.Label(
            filter_header,
            text="Combine filters to narrow your results.",
            bg=self.theme["surface"],
            fg=self.theme["muted"],
            font=("Segoe UI", 8)
        ).pack(
            anchor="w",
            pady=(4, 0)
        )

        # ============================================================
        # SCROLLABLE FILTER AREA
        # ============================================================

        filter_area = tk.Frame(
            filter_shell,
            bg=self.theme["surface"]
        )
        filter_area.pack(
            fill="both",
            expand=True,
            padx=8,
            pady=(0, 8)
        )

        self.filter_canvas = tk.Canvas(
            filter_area,
            bg=self.theme["surface"],
            highlightthickness=0,
            bd=0
        )

        self.filter_scrollbar = ttk.Scrollbar(
            filter_area,
            orient="vertical",
            command=self.filter_canvas.yview
        )

        self.filter_canvas.configure(
            yscrollcommand=self.filter_scrollbar.set
        )

        self.filter_scrollbar.pack(
            side="right",
            fill="y"
        )

        self.filter_canvas.pack(
            side="left",
            fill="both",
            expand=True
        )

        form = tk.Frame(
            self.filter_canvas,
            bg=self.theme["surface"]
        )

        self.filter_window = self.filter_canvas.create_window(
            (0, 0),
            window=form,
            anchor="nw"
        )

        # Update vertical scroll region when controls change size.
        form.bind(
            "<Configure>",
            lambda event: self.filter_canvas.configure(
                scrollregion=self.filter_canvas.bbox("all")
            )
        )

        # Keep the inner form exactly as wide as the canvas.
        self.filter_canvas.bind(
            "<Configure>",
            self._resize_filter_form
        )

        # Mouse-wheel scrolling only while pointer is over the filter area.
        self.filter_canvas.bind(
            "<Enter>",
            self._enable_filter_wheel
        )
        self.filter_canvas.bind(
            "<Leave>",
            self._disable_filter_wheel
        )

        # ============================================================
        # SEARCH
        # ============================================================

        self.add_label(
            form,
            "Search ID / Name / City / Email / Phone"
        )

        self.search = ttk.Entry(form)
        self.search.pack(
            fill="x",
            padx=12,
            ipady=6
        )

        self.search.bind(
            "<KeyRelease>",
            lambda event: self.apply()
        )

        # ============================================================
        # DEPARTMENT
        # ============================================================

        self.add_label(form, "Department")

        self.department = ttk.Combobox(
            form,
            state="readonly"
        )
        self.department.pack(
            fill="x",
            padx=12,
            ipady=5
        )

        # ============================================================
        # GENDER
        # ============================================================

        self.add_label(form, "Gender")

        self.gender = ttk.Combobox(
            form,
            state="readonly",
            values=[
                "All Genders",
                "Male",
                "Female",
                "Other"
            ]
        )
        self.gender.set("All Genders")
        self.gender.pack(
            fill="x",
            padx=12,
            ipady=5
        )

        # ============================================================
        # STATUS
        # ============================================================

        self.add_label(form, "Employment Status")

        self.status = ttk.Combobox(
            form,
            state="readonly",
            values=[
                "All Status",
                "Active",
                "On Leave",
                "Inactive"
            ]
        )
        self.status.set("All Status")
        self.status.pack(
            fill="x",
            padx=12,
            ipady=5
        )

        # ============================================================
        # PERFORMANCE
        # ============================================================

        self.add_label(form, "Performance")

        self.performance = ttk.Combobox(
            form,
            state="readonly",
            values=[
                "All Performance",
                "Excellent",
                "Good",
                "Average",
                "Needs Improvement"
            ]
        )
        self.performance.set("All Performance")
        self.performance.pack(
            fill="x",
            padx=12,
            ipady=5
        )

        # ============================================================
        # SALARY
        # ============================================================

        self.add_label(form, "Salary Condition")

        salary_row = tk.Frame(
            form,
            bg=self.theme["surface"]
        )
        salary_row.pack(
            fill="x",
            padx=12
        )

        self.salary_op = ttk.Combobox(
            salary_row,
            state="readonly",
            values=[
                ">",
                ">=",
                "<",
                "<=",
                "="
            ],
            width=6
        )
        self.salary_op.set(">=")
        self.salary_op.pack(
            side="left",
            ipady=5
        )

        self.salary_value = ttk.Entry(
            salary_row
        )
        self.salary_value.pack(
            side="left",
            fill="x",
            expand=True,
            padx=(8, 0),
            ipady=6
        )

        self.add_label(
            form,
            "Salary Max (optional range)"
        )

        self.salary_max = ttk.Entry(form)
        self.salary_max.pack(
            fill="x",
            padx=12,
            ipady=6
        )

        # ============================================================
        # AGE
        # ============================================================

        self.add_label(form, "Age Condition")

        age_row = tk.Frame(
            form,
            bg=self.theme["surface"]
        )
        age_row.pack(
            fill="x",
            padx=12
        )

        self.age_op = ttk.Combobox(
            age_row,
            state="readonly",
            values=[
                ">",
                ">=",
                "<",
                "<=",
                "="
            ],
            width=6
        )
        self.age_op.set(">=")
        self.age_op.pack(
            side="left",
            ipady=5
        )

        self.age_value = ttk.Entry(
            age_row
        )
        self.age_value.pack(
            side="left",
            fill="x",
            expand=True,
            padx=(8, 0),
            ipady=6
        )

        self.add_label(
            form,
            "Age Max (optional range)"
        )

        self.age_max = ttk.Entry(form)
        self.age_max.pack(
            fill="x",
            padx=12,
            ipady=6
        )

        # ============================================================
        # CITY
        # ============================================================

        self.add_label(form, "City")

        self.city = ttk.Entry(form)
        self.city.pack(
            fill="x",
            padx=12,
            ipady=6
        )

        # ============================================================
        # SORTING
        # ============================================================

        tk.Frame(
            form,
            height=1,
            bg=self.theme["border"]
        ).pack(
            fill="x",
            padx=12,
            pady=(14, 8)
        )

        self.add_label(form, "Sort By")

        self.sort = ttk.Combobox(
            form,
            state="readonly",
            values=[
                "EmployeeID",
                "Name",
                "Department",
                "Salary",
                "Age",
                "City",
                "JoinDate",
                "Status",
                "Performance"
            ]
        )
        self.sort.set("Name")
        self.sort.pack(
            fill="x",
            padx=12,
            ipady=5
        )

        self.sort_order = ttk.Combobox(
            form,
            state="readonly",
            values=[
                "Ascending",
                "Descending"
            ]
        )
        self.sort_order.set("Ascending")
        self.sort_order.pack(
            fill="x",
            padx=12,
            pady=(6, 0),
            ipady=5
        )

        # ============================================================
        # ACTION BUTTONS
        # ============================================================

        button_area = tk.Frame(
            form,
            bg=self.theme["surface"]
        )
        button_area.pack(
            fill="x",
            padx=12,
            pady=18
        )

        AnimatedButton(
            button_area,
            self.theme["primary"],
            self.theme["primary2"],
            text="Apply Filters",
            command=self.apply,
            fg="white",
            font=("Segoe UI", 9, "bold"),
            cursor="hand2"
        ).pack(
            fill="x",
            ipady=8,
            pady=3
        )

        AnimatedButton(
            button_area,
            self.theme["surface2"],
            self.theme["primary"],
            text="Reset / Show All",
            command=self.reset,
            fg=self.theme["text"],
            font=("Segoe UI", 9, "bold"),
            cursor="hand2"
        ).pack(
            fill="x",
            ipady=8,
            pady=3
        )

        AnimatedButton(
            button_area,
            self.theme["success"],
            self.theme["success"],
            text="Export Filtered CSV",
            command=self.export,
            fg="white",
            font=("Segoe UI", 9, "bold"),
            cursor="hand2"
        ).pack(
            fill="x",
            ipady=8,
            pady=3
        )

        # ============================================================
        # RIGHT RESULTS PANEL
        # ============================================================

        results = tk.Frame(
            page,
            bg=self.theme["surface"],
            highlightthickness=1,
            highlightbackground=self.theme["border"]
        )
        results.pack(
            side="left",
            fill="both",
            expand=True
        )

        # Results header
        results_header = tk.Frame(
            results,
            bg=self.theme["surface"],
            height=58
        )
        results_header.pack(
            fill="x"
        )
        results_header.pack_propagate(False)

        tk.Label(
            results_header,
            text="Filtered Results",
            bg=self.theme["surface"],
            fg=self.theme["text"],
            font=("Segoe UI", 14, "bold")
        ).pack(
            side="left",
            padx=16
        )

        self.result_text = tk.Label(
            results_header,
            text="",
            bg=self.theme["surface"],
            fg=self.theme["muted"],
            anchor="e",
            font=("Segoe UI", 8)
        )
        self.result_text.pack(
            side="right",
            fill="x",
            expand=True,
            padx=16
        )

        # ============================================================
        # RESULTS TABLE + BOTH SCROLLBARS
        # ============================================================

        table = tk.Frame(
            results,
            bg=self.theme["surface"]
        )
        table.pack(
            fill="both",
            expand=True,
            padx=10,
            pady=(0, 10)
        )

        cols = ALL_COLUMNS

        self.tree = ttk.Treeview(
            table,
            columns=cols,
            show="headings"
        )

        widths = {
            "EmployeeID": 80,
            "Name": 135,
            "Department": 115,
            "Salary": 105,
            "Age": 60,
            "City": 115,
            "Gender": 80,
            "Email": 180,
            "Phone": 115,
            "JoinDate": 105,
            "Status": 95,
            "Performance": 130
        }

        for column in cols:
            self.tree.heading(
                column,
                text=column
            )
            self.tree.column(
                column,
                width=widths[column],
                minwidth=60,
                anchor="center",
                stretch=False
            )

        vertical_scrollbar = ttk.Scrollbar(
            table,
            orient="vertical",
            command=self.tree.yview
        )

        horizontal_scrollbar = ttk.Scrollbar(
            table,
            orient="horizontal",
            command=self.tree.xview
        )

        self.tree.configure(
            yscrollcommand=vertical_scrollbar.set,
            xscrollcommand=horizontal_scrollbar.set
        )

        self.tree.grid(
            row=0,
            column=0,
            sticky="nsew"
        )

        vertical_scrollbar.grid(
            row=0,
            column=1,
            sticky="ns"
        )

        horizontal_scrollbar.grid(
            row=1,
            column=0,
            sticky="ew"
        )

        table.grid_rowconfigure(
            0,
            weight=1
        )
        table.grid_columnconfigure(
            0,
            weight=1
        )

        # Existing logic — unchanged.
        self.load_departments()
        self.bind_filters()
        self.apply()

    def _resize_filter_form(self, event):
        """Keep the filter form width synchronized with the canvas."""
        self.filter_canvas.itemconfigure(
            self.filter_window,
            width=event.width
        )

    def _filter_mousewheel(self, event):
        """Scroll the filter panel, except when the pointer is over a dropdown."""
        # Do not let the filter-panel scrollbar react to mouse-wheel events
        # while a ttk.Combobox or its dropdown Listbox is under the pointer.
        widget_class = event.widget.winfo_class()

        if widget_class in ("TCombobox", "Listbox"):
            return

        # Also catch Tk's temporary combobox popdown widgets.
        widget_path = str(event.widget).lower()
        if "popdown" in widget_path:
            return

        if event.num == 4:
            self.filter_canvas.yview_scroll(-2, "units")
        elif event.num == 5:
            self.filter_canvas.yview_scroll(2, "units")
        else:
            self.filter_canvas.yview_scroll(
                int(-event.delta / 60),
                "units"
            )

    def _enable_filter_wheel(self, _event=None):
        """Enable mouse wheel while pointer is inside filter canvas."""
        self.filter_canvas.bind_all(
            "<MouseWheel>",
            self._filter_mousewheel
        )
        self.filter_canvas.bind_all(
            "<Button-4>",
            self._filter_mousewheel
        )
        self.filter_canvas.bind_all(
            "<Button-5>",
            self._filter_mousewheel
        )

    def _disable_filter_wheel(self, _event=None):
        """Stop the filter canvas from stealing mouse wheel events."""
        self.filter_canvas.unbind_all("<MouseWheel>")
        self.filter_canvas.unbind_all("<Button-4>")
        self.filter_canvas.unbind_all("<Button-5>")

    def add_label(self, parent, text):
        tk.Label(
            parent,
            text=text,
            bg=self.theme["surface"],
            fg=self.theme["muted"],
            font=("Segoe UI", 8, "bold")
        ).pack(
            anchor="w",
            padx=12,
            pady=(10, 3)
        )
    def bind_filters(self):
        for widget in [
            self.department, self.gender, self.status,
            self.performance, self.salary_op, self.age_op,
            self.sort, self.sort_order
        ]:
            widget.bind("<<ComboboxSelected>>", lambda e: self.apply())

        for widget in [
            self.salary_value, self.salary_max,
            self.age_value, self.age_max, self.city
        ]:
            widget.bind("<Return>", lambda e: self.apply())

    def load_departments(self):
        values = sorted(
            self.app.store.df["Department"]
            .dropna().astype(str).str.strip().unique().tolist()
        )
        self.department["values"] = ["All Departments"] + values
        self.department.set("All Departments")

    @staticmethod
    def numeric_condition(series, op, value):
        if op == ">":
            return series > value
        if op == ">=":
            return series >= value
        if op == "<":
            return series < value
        if op == "<=":
            return series <= value
        return series == value

    def apply(self):
        df = self.app.store.df.copy()

        if df.empty:
            self.show_results(df)
            return

        # 1. Global text search.
        q = self.search.get().strip().lower()
        if q:
            mask = pd.Series(False, index=df.index)
            for col in ["EmployeeID", "Name", "City", "Email", "Phone", "Department"]:
                mask |= df[col].astype(str).str.lower().str.contains(
                    q, na=False, regex=False
                )
            df = df[mask]

        # 2. Department.
        if self.department.get() != "All Departments":
            df = df[
                df["Department"].str.lower()
                == self.department.get().strip().lower()
            ]

        # 3. Gender.
        if self.gender.get() != "All Genders":
            df = df[
                df["Gender"].str.lower()
                == self.gender.get().strip().lower()
            ]

        # 4. Status.
        if self.status.get() != "All Status":
            df = df[
                df["Status"].str.lower()
                == self.status.get().strip().lower()
            ]

        # 5. Performance.
        if self.performance.get() != "All Performance":
            df = df[
                df["Performance"].str.lower()
                == self.performance.get().strip().lower()
            ]

        # 6. City contains.
        city = self.city.get().strip().lower()
        if city:
            df = df[
                df["City"].astype(str).str.lower().str.contains(
                    city, na=False, regex=False
                )
            ]

        # 7. Salary condition + optional max.
        salary_text = self.salary_value.get().strip()
        salary_max_text = self.salary_max.get().strip()
        if salary_text:
            try:
                salary = pd.to_numeric(df["Salary"], errors="coerce")
                low = float(salary_text)
                if salary_max_text:
                    high = float(salary_max_text)
                    if high < low:
                        raise ValueError("Salary max must be >= salary value.")
                    df = df[salary.between(low, high)]
                else:
                    df = df[
                        self.numeric_condition(
                            salary, self.salary_op.get(), low
                        )
                    ]
            except ValueError as e:
                self.result_text.config(text=f"Filter error: {e}")
                return

        # 8. Age condition + optional max.
        age_text = self.age_value.get().strip()
        age_max_text = self.age_max.get().strip()
        if age_text:
            try:
                age = pd.to_numeric(df["Age"], errors="coerce")
                low = int(age_text)
                if age_max_text:
                    high = int(age_max_text)
                    if high < low:
                        raise ValueError("Age max must be >= age value.")
                    df = df[age.between(low, high)]
                else:
                    df = df[
                        self.numeric_condition(
                            age, self.age_op.get(), low
                        )
                    ]
            except ValueError as e:
                self.result_text.config(text=f"Filter error: {e}")
                return

        # 9. Sorting.
        sort_col = self.sort.get()
        if sort_col in df.columns:
            df = df.sort_values(
                by=sort_col,
                ascending=self.sort_order.get() == "Ascending",
                na_position="last"
            )

        self.current_view = df.copy()
        self.show_results(df)

    def show_results(self, df):
        self.tree.delete(*self.tree.get_children())
        for _, row in df.iterrows():
            self.tree.insert(
                "", "end", values=[row[c] for c in ALL_COLUMNS]
            )

        total = len(self.app.store.df)
        count = len(df)
        self.result_text.config(
            text=f"Showing {count} of {total} employees • "
                 f"All active filters are combined for optimized results."
        )

    def reset(self):
        self.search.delete(0, tk.END)
        self.department.set("All Departments")
        self.gender.set("All Genders")
        self.status.set("All Status")
        self.performance.set("All Performance")
        self.salary_op.set(">=")
        self.salary_value.delete(0, tk.END)
        self.salary_max.delete(0, tk.END)
        self.age_op.set(">=")
        self.age_value.delete(0, tk.END)
        self.age_max.delete(0, tk.END)
        self.city.delete(0, tk.END)
        self.sort.set("Name")
        self.sort_order.set("Ascending")
        self.apply()

    def export(self):
        if self.current_view.empty:
            messagebox.showwarning("Export", "There are no filtered results.")
            return
        path = filedialog.asksaveasfilename(
            title="Export Filtered Results",
            defaultextension=".csv",
            filetypes=[("CSV Files", "*.csv")]
        )
        if path:
            self.current_view.to_csv(path, index=False)
            self.app.log(
                "EXPORT",
                f"Exported {len(self.current_view)} filtered records."
            )
            messagebox.showinfo("Export Complete", "Filtered CSV exported.")