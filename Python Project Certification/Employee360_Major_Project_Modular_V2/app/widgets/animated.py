import tkinter as tk
from tkinter import ttk, filedialog, messagebox


class AnimatedButton(tk.Button):
    def __init__(self, master, normal, hover, **kwargs):
        self.normal_bg = normal
        self.hover_bg = hover
        super().__init__(
            master,
            bg=normal,
            activebackground=hover,
            bd=0,
            relief="flat",
            highlightthickness=0,
            **kwargs
        )
        self.bind("<Enter>", self._enter)
        self.bind("<Leave>", self._leave)

    def _enter(self, _=None):
        self.configure(bg=self.hover_bg)

    def _leave(self, _=None):
        self.configure(bg=self.normal_bg)


class ScrollableFrame(tk.Frame):
    """Reusable responsive vertical scrolling container."""

    def __init__(self, parent, theme, width=None, **kwargs):
        super().__init__(
            parent,
            bg=theme["bg"],
            **kwargs
        )
        self.theme = theme

        self.canvas = tk.Canvas(
            self,
            bg=theme["bg"],
            highlightthickness=0,
            bd=0
        )

        self.scrollbar = ttk.Scrollbar(
            self,
            orient="vertical",
            command=self.canvas.yview
        )

        self.canvas.configure(
            yscrollcommand=self.scrollbar.set
        )

        self.inner = tk.Frame(
            self.canvas,
            bg=theme["bg"]
        )

        self.window_id = self.canvas.create_window(
            (0, 0),
            window=self.inner,
            anchor="nw"
        )

        self.canvas.pack(
            side="left",
            fill="both",
            expand=True
        )
        self.scrollbar.pack(
            side="right",
            fill="y"
        )

        self.inner.bind(
            "<Configure>",
            lambda e: self.canvas.configure(
                scrollregion=self.canvas.bbox("all")
            )
        )

        self.canvas.bind(
            "<Configure>",
            lambda e: self.canvas.itemconfigure(
                self.window_id,
                width=e.width
            )
        )

        self.canvas.bind("<Enter>", self._bind_wheel)
        self.canvas.bind("<Leave>", self._unbind_wheel)

    def _wheel(self, event):
        if event.num == 4:
            self.canvas.yview_scroll(-2, "units")
        elif event.num == 5:
            self.canvas.yview_scroll(2, "units")
        else:
            self.canvas.yview_scroll(
                int(-event.delta / 60),
                "units"
            )

    def _bind_wheel(self, _=None):
        self.canvas.bind_all(
            "<MouseWheel>",
            self._wheel
        )
        self.canvas.bind_all(
            "<Button-4>",
            self._wheel
        )
        self.canvas.bind_all(
            "<Button-5>",
            self._wheel
        )

    def _unbind_wheel(self, _=None):
        self.canvas.unbind_all("<MouseWheel>")
        self.canvas.unbind_all("<Button-4>")
        self.canvas.unbind_all("<Button-5>")


class AnimatedKPI(tk.Frame):
    def __init__(self, parent, theme, title, accent):
        super().__init__(
            parent,
            bg=theme["surface"],
            highlightthickness=1,
            highlightbackground=theme["border"],
            height=122
        )
        self.pack_propagate(False)
        self.theme = theme
        self.accent = accent
        self.current = 0
        self.target = 0
        self.prefix = ""
        self.decimals = 0

        tk.Frame(
            self,
            bg=accent,
            width=4
        ).pack(
            side="left",
            fill="y"
        )

        self.value = tk.Label(
            self,
            text="0",
            bg=theme["surface"],
            fg=accent,
            font=("Segoe UI", 23, "bold")
        )
        self.value.pack(
            anchor="w",
            padx=18,
            pady=(19, 0)
        )

        tk.Label(
            self,
            text=title,
            bg=theme["surface"],
            fg=theme["muted"],
            font=("Segoe UI", 9, "bold")
        ).pack(
            anchor="w",
            padx=18,
            pady=(3, 0)
        )

    def animate(self, target, prefix="", decimals=0):
        self.target = float(target or 0)
        self.current = 0
        self.prefix = prefix
        self.decimals = decimals
        self._tick()

    def _tick(self):
        diff = self.target - self.current

        if abs(diff) < max(
            0.35,
            abs(self.target) * 0.018
        ):
            self.current = self.target
        else:
            self.current += diff * 0.15

        if self.decimals:
            text = (
                f"{self.prefix}"
                f"{self.current:,.{self.decimals}f}"
            )
        else:
            text = (
                f"{self.prefix}"
                f"{int(self.current):,}"
            )

        self.value.configure(text=text)

        if self.current != self.target:
            self.after(
                18,
                self._tick
            )
