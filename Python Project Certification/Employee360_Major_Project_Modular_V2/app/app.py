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
    "bg": "#f3f6fa", "surface": "#ffffff", "surface2": "#edf2f7",
    "text": "#172033", "muted": "#7b8798", "primary": "#2563eb",
    "primary2": "#1d4ed8", "success": "#16a34a", "warning": "#d97706",
    "danger": "#b91c1c", "border": "#e3e8ef", "sidebar": "#0f1728",
    "sidebar2": "#1d2a3d", "sidebar_text": "#e7edf6",
    "sidebar_muted": "#8d9aae"
}

DARK = {
    "bg": "#0a111e", "surface": "#111b2b", "surface2": "#1a2638",
    "text": "#f7f9fc", "muted": "#9aa8bb", "primary": "#4f8cff",
    "primary2": "#3578ee", "success": "#3bc477", "warning": "#f2ad45",
    "danger": "#ef6666", "border": "#2b3a50", "sidebar": "#070d18",
    "sidebar2": "#1a273a", "sidebar_text": "#e9eef7",
    "sidebar_muted": "#8e9bb0"
}

from app.services.csv_store import CSVStore
from app.widgets.animated import AnimatedButton
from app.pages.login import LoginWindow
from app.pages.dashboard_page import DashboardPage
from app.pages.employee_page import EmployeePage
from app.pages.search_filter_page import SearchFilterPage
from app.pages.analytics_page import AnalyticsPage
from app.pages.reports_page import ReportsPage
from app.pages.activity_page import ActivityPage

class App:
    def __init__(self):
        self.root = tk.Tk()
        self.root.withdraw()
        self.theme = LIGHT
        self.dark_mode = False
        self.store = CSVStore()
        self.activity = []
        self.dashboard = None
        self.login = None

        # Load the bundled starter CSV automatically so the dashboard is not
        # empty on first launch. Users can replace it at any time with the
        # Import CSV buttons.
        self.load_startup_csv()

        self.setup_styles()
        self.login = LoginWindow(self)

        # Keep Tk's event loop alive. Without this, the login window is
        # created and then the Python process exits immediately.
        self.root.protocol("WM_DELETE_WINDOW", self.shutdown)
        self.root.mainloop()

    def load_startup_csv(self):
        """Load a bundled/user CSV automatically when one is available."""
        project_root = os.path.abspath(
            os.path.join(os.path.dirname(__file__), os.pardir)
        )

        candidates = [
            # Bundled project dataset.
            os.path.join(
                project_root, "data", "employees_Employee360_ready.csv"
            ),
            # Common user locations.
            os.path.join(project_root, "employees.csv"),
            os.path.join(project_root, "data", "employees.csv"),
            os.path.join(os.getcwd(), "employees.csv"),
            os.path.join(os.getcwd(), "data", "employees.csv"),
        ]

        for path in candidates:
            if os.path.isfile(path):
                try:
                    self.store.load_csv(path)
                    self.log(
                        "STARTUP",
                        f"Loaded {len(self.store.df)} records from "
                        f"{os.path.basename(path)}"
                    )
                    return True
                except Exception:
                    # Try the next candidate instead of preventing the app
                    # from opening.
                    continue

        # No CSV is available: use the built-in demo records so every page
        # still has usable data until the user imports their own CSV.
        self.store.make_sample()
        self.log(
            "STARTUP",
            f"No CSV found; loaded {len(self.store.df)} demo records."
        )
        return False

    def setup_styles(self):
        style = ttk.Style()
        try:
            style.theme_use("clam")
        except tk.TclError:
            pass

        t = self.theme
        style.configure(
            "TEntry", padding=7,
            fieldbackground=t["surface"], foreground=t["text"],
            bordercolor=t["border"]
        )
        style.configure(
            "TCombobox", padding=5,
            fieldbackground=t["surface"], foreground=t["text"]
        )
        style.configure(
            "Treeview",
            background=t["surface"], foreground=t["text"],
            fieldbackground=t["surface"], rowheight=30,
            bordercolor=t["border"], font=("Segoe UI", 9)
        )
        style.configure(
            "Treeview.Heading",
            background=t["surface2"], foreground=t["text"],
            font=("Segoe UI", 9, "bold"), padding=7
        )
        style.map(
            "Treeview",
            background=[("selected", t["primary"])],
            foreground=[("selected", "white")]
        )

    def toggle_theme(self):
        self.dark_mode = not self.dark_mode
        self.theme = DARK if self.dark_mode else LIGHT
        self.setup_styles()

        # Rebuild current application page with new theme.
        if self.dashboard and self.dashboard.window.winfo_exists():
            self.dashboard.rebuild()

    def open_dashboard(self):
        self.dashboard = Dashboard(self)
        self.dashboard.window.deiconify()

    def log(self, action, details):
        self.activity.insert(
            0, {
                "time": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                "action": action,
                "details": details
            }
        )
        self.activity = self.activity[:100]

    def import_csv_dialog(self):
        path = filedialog.askopenfilename(
            title="Import Your Employee CSV",
            filetypes=[("CSV Files", "*.csv")]
        )
        if not path:
            return False
        try:
            old = len(self.store.df)
            self.store.load_csv(path)
            self.log(
                "IMPORT",
                f"Loaded {len(self.store.df)} records from {os.path.basename(path)}"
            )
            return True
        except Exception as e:
            messagebox.showerror("CSV Import Error", str(e))
            return False

    def save(self):
        if self.store.save_csv():
            self.log(
                "SAVE",
                f"Saved {len(self.store.df)} records to "
                f"{os.path.basename(self.store.file_path)}"
            )
            return True
        return False

    def shutdown(self):
        self.root.destroy()

class Dashboard:
    def __init__(self, app):
        self.app = app
        self.theme = app.theme
        self.window = tk.Toplevel(app.root)
        self.window.title(APP_TITLE)
        self.window.geometry("1500x900")
        self.window.minsize(1050, 650)
        self.window.configure(bg=self.theme["bg"])
        self.window.protocol("WM_DELETE_WINDOW", app.shutdown)

        self.page = "Dashboard"
        self.rebuild()

    def rebuild(self):
        for child in self.window.winfo_children():
            child.destroy()

        self.theme = self.app.theme
        self.window.configure(bg=self.theme["bg"])
        self.build_shell()
        self.navigate(self.page)

    def build_shell(self):
        # Reference-matched application shell.
        # This method only controls presentation/navigation widgets.
        sidebar_width = 235

        self.sidebar = tk.Frame(
            self.window,
            bg=self.theme["sidebar"],
            width=sidebar_width
        )
        self.sidebar.pack(side="left", fill="y")
        self.sidebar.pack_propagate(False)

        # ------------------------------------------------------------
        # Brand block: logo above EMPLOYEE 360, matching the reference.
        # ------------------------------------------------------------
        brand = tk.Frame(
            self.sidebar,
            bg=self.theme["sidebar"]
        )
        brand.pack(
            fill="x",
            padx=20,
            pady=(22, 8)
        )

        logo_path = os.path.abspath(
            os.path.join(
                os.path.dirname(__file__),
                os.pardir,
                "assets",
                "employee360_logo.png"
            )
        )

        try:
            self.sidebar_logo = tk.PhotoImage(
                master=self.window,
                file=logo_path
            )
            # Prepared logo is 256x256. Display at 58x58.
            factor = max(1, self.sidebar_logo.width() // 58)
            self.sidebar_logo = self.sidebar_logo.subsample(factor, factor)

            tk.Label(
                brand,
                image=self.sidebar_logo,
                bg=self.theme["sidebar"],
                bd=0,
                highlightthickness=0
            ).pack(
                anchor="w",
                pady=(0, 5)
            )
        except tk.TclError:
            # Fallback keeps the shell usable if the optional image is missing.
            tk.Label(
                brand,
                text="●",
                bg=self.theme["sidebar"],
                fg=self.theme["primary"],
                font=("Segoe UI", 25, "bold")
            ).pack(anchor="w")

        tk.Label(
            brand,
            text="EMPLOYEE\n360",
            bg=self.theme["sidebar"],
            fg="white",
            font=("Segoe UI", 22, "bold"),
            justify="left"
        ).pack(
            anchor="w"
        )

        tk.Label(
            brand,
            text="Workforce Intelligence Suite",
            bg=self.theme["sidebar"],
            fg=self.theme.get("sidebar_muted", "#8d9aae"),
            font=("Segoe UI", 8)
        ).pack(
            anchor="w",
            pady=(7, 14)
        )

        # ------------------------------------------------------------
        # Navigation
        # ------------------------------------------------------------
        self.nav = {}
        items = [
            ("Dashboard", "⌂"),
            ("Employees", "▣"),
            ("Search & Filters", "⌕"),
            ("Analytics", "◈"),
            ("Reports", "▤"),
            ("Activity Log", "◷")
        ]

        nav_area = tk.Frame(
            self.sidebar,
            bg=self.theme["sidebar"]
        )
        nav_area.pack(
            fill="x",
            padx=10
        )

        for name, icon in items:
            btn = tk.Button(
                nav_area,
                text=f"  {icon}   {name}",
                anchor="w",
                command=lambda n=name: self.navigate(n),
                bg=self.theme["sidebar"],
                fg=self.theme["sidebar_text"],
                activebackground=self.theme["sidebar2"],
                activeforeground="white",
                bd=0,
                relief="flat",
                highlightthickness=0,
                font=("Segoe UI", 10, "bold"),
                cursor="hand2"
            )
            btn.pack(
                fill="x",
                pady=2,
                ipady=9
            )
            self.nav[name] = btn

            # Reference-like hover state without changing navigation logic.
            btn.bind(
                "<Enter>",
                lambda e, b=btn, n=name: (
                    b.configure(
                        bg=self.theme["sidebar2"]
                        if self.page != n
                        else self.theme["sidebar2"]
                    )
                )
            )
            btn.bind(
                "<Leave>",
                lambda e, b=btn, n=name: b.configure(
                    bg=self.theme["sidebar2"]
                    if self.page == n
                    else self.theme["sidebar"]
                )
            )

        # ------------------------------------------------------------
        # Bottom actions
        # ------------------------------------------------------------
        bottom = tk.Frame(
            self.sidebar,
            bg=self.theme["sidebar"]
        )
        bottom.pack(
            side="bottom",
            fill="x",
            padx=10,
            pady=15
        )

        AnimatedButton(
            bottom,
            self.theme["surface2"],
            "#ffffff",
            text="  ⚙  Toggle Theme",
            command=self.app.toggle_theme,
            fg=self.theme["text"],
            font=("Segoe UI", 9, "bold"),
            cursor="hand2"
        ).pack(
            fill="x",
            ipady=7,
            pady=3
        )

        AnimatedButton(
            bottom,
            "#a91d20",
            "#c92b2f",
            text="  Logout",
            command=self.logout,
            fg="white",
            font=("Segoe UI", 9, "bold"),
            cursor="hand2"
        ).pack(
            fill="x",
            ipady=7,
            pady=3
        )

        self.main = tk.Frame(
            self.window,
            bg=self.theme["bg"]
        )
        self.main.pack(
            side="left",
            fill="both",
            expand=True
        )

    def navigate(self, page):
        self.page = page
        for child in self.main.winfo_children():
            child.destroy()

        for name, btn in self.nav.items():
            btn.configure(
                bg=self.theme["sidebar2"] if name == page else self.theme["sidebar"]
            )

        if page == "Dashboard":
            DashboardPage(self.main, self.app)
        elif page == "Employees":
            EmployeePage(self.main, self.app)
        elif page == "Search & Filters":
            SearchFilterPage(self.main, self.app)
        elif page == "Analytics":
            AnalyticsPage(self.main, self.app)
        elif page == "Reports":
            ReportsPage(self.main, self.app)
        elif page == "Activity Log":
            ActivityPage(self.main, self.app)

    def logout(self):
        if messagebox.askyesno("Logout", "Do you want to logout?"):
            self.window.destroy()
            self.app.login = LoginWindow(self.app)
