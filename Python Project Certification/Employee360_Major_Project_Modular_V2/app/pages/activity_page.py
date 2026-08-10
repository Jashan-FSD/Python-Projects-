import tkinter as tk
from tkinter import ttk, filedialog, messagebox
import pandas as pd
import os
from datetime import datetime
from matplotlib.figure import Figure
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg

from app.widgets.header import Header

class ActivityPage:
    def __init__(self, parent, app):
        self.parent = parent
        self.app = app
        self.theme = app.theme
        self.build()

    def build(self):
        Header(
            self.parent, self.theme, "Activity Log",
            "Recent actions performed during this application session"
        )

        panel = tk.Frame(
            self.parent, bg=self.theme["surface"],
            highlightthickness=1, highlightbackground=self.theme["border"]
        )
        panel.pack(fill="both", expand=True, padx=28, pady=12)

        cols = ["Time", "Action", "Details"]
        tree = ttk.Treeview(panel, columns=cols, show="headings")
        for c, width in [("Time", 180), ("Action", 110), ("Details", 700)]:
            tree.heading(c, text=c)
            tree.column(c, width=width, anchor="center")

        sy = ttk.Scrollbar(panel, orient="vertical", command=tree.yview)
        sx = ttk.Scrollbar(panel, orient="horizontal", command=tree.xview)
        tree.configure(yscrollcommand=sy.set, xscrollcommand=sx.set)

        tree.grid(row=0, column=0, sticky="nsew", padx=(8, 0), pady=8)
        sy.grid(row=0, column=1, sticky="ns", pady=8)
        sx.grid(row=1, column=0, sticky="ew", padx=8)

        panel.grid_rowconfigure(0, weight=1)
        panel.grid_columnconfigure(0, weight=1)

        for item in self.app.activity:
            tree.insert(
                "", "end",
                values=(item["time"], item["action"], item["details"])
            )