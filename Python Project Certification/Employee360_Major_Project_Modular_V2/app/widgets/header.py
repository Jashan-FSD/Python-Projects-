import tkinter as tk
from tkinter import ttk, filedialog, messagebox
from app.widgets.animated import AnimatedButton


class Header:
    """Shared clean page header. Presentation only."""

    def __init__(self, parent, theme, title, subtitle, refresh=None):
        frame = tk.Frame(
            parent,
            bg=theme["bg"]
        )
        frame.pack(
            fill="x",
            padx=28,
            pady=(24, 12)
        )

        left = tk.Frame(
            frame,
            bg=theme["bg"]
        )
        left.pack(
            side="left",
            fill="x",
            expand=True
        )

        tk.Label(
            left,
            text=title,
            bg=theme["bg"],
            fg=theme["text"],
            font=("Segoe UI", 23, "bold")
        ).pack(
            anchor="w"
        )

        tk.Label(
            left,
            text=subtitle,
            bg=theme["bg"],
            fg=theme["muted"],
            font=("Segoe UI", 9)
        ).pack(
            anchor="w",
            pady=(4, 0)
        )

        if refresh:
            AnimatedButton(
                frame,
                theme["primary"],
                theme["primary2"],
                text="↻  Refresh",
                command=refresh,
                fg="white",
                font=("Segoe UI", 9, "bold"),
                cursor="hand2"
            ).pack(
                side="right",
                ipadx=13,
                ipady=6
            )
