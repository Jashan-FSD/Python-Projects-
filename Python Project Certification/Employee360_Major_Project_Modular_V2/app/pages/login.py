import tkinter as tk
import os
from tkinter import ttk, messagebox


class LoginWindow:
    """
    Modern animated Employee 360 login screen.

    The login logic remains:
        Username: admin
        Password: 1234

    This module is intentionally self-contained so the login UI can be
    redesigned without touching the dashboard or other project pages.
    """

    def __init__(self, app):
        self.app = app
        self.theme = app.theme

        self.window = tk.Toplevel(app.root)
        self.window.title("Employee 360 - Secure Login")
        self.window.geometry("900x700")
        self.window.minsize(720, 600)
        self.window.configure(bg=self.theme["bg"])
        self.window.protocol("WM_DELETE_WINDOW", app.shutdown)

        self._center_window()
        self._setup_styles()

        self.canvas = tk.Canvas(
            self.window,
            bg=self.theme["bg"],
            highlightthickness=0,
            bd=0
        )
        self.canvas.pack(fill="both", expand=True)

        # Animation state
        self._time = 0
        self._particles = []
        self._card_y = 0.54
        self._card_scale = 0.94
        self._button_hover = False
        self._error_label = None

        self._create_background()
        self._create_card()
        self._create_fields()
        self._bind_events()

        # Start smooth animations.
        self._animate_background()
        self._animate_card()
        self._pulse_logo()

    # ============================================================
    # WINDOW / THEME
    # ============================================================

    def _center_window(self):
        self.window.update_idletasks()

        width = 900
        height = 700

        x = (self.window.winfo_screenwidth() - width) // 2
        y = (self.window.winfo_screenheight() - height) // 2

        self.window.geometry(
            f"{width}x{height}+{max(0, x)}+{max(0, y)}"
        )

    def _setup_styles(self):
        style = ttk.Style(self.window)

        try:
            style.theme_use("clam")
        except tk.TclError:
            pass

        style.configure(
            "Login.TEntry",
            fieldbackground=self.theme["surface"],
            background=self.theme["surface"],
            foreground=self.theme["text"],
            borderwidth=0,
            relief="flat",
            padding=(10, 7)
        )

    # ============================================================
    # BACKGROUND
    # ============================================================

    def _create_background(self):
        self.window.bind(
            "<Configure>",
            self._on_resize
        )

        # Decorative skyline / glassy background.
        self._draw_background()

        # Create subtle floating particles.
        for index in range(18):
            x = 0.03 + ((index * 0.137) % 0.94)
            y = 0.08 + ((index * 0.217) % 0.82)
            radius = 1.5 + (index % 3) * 0.8

            particle = self.canvas.create_oval(
                0, 0, 0, 0,
                fill=self._particle_color(),
                outline=""
            )

            self._particles.append({
                "id": particle,
                "x": x,
                "y": y,
                "radius": radius,
                "speed": 0.00035 + (index % 4) * 0.00012,
                "phase": index * 0.9
            })

    def _draw_background(self):
        width = max(1, self.canvas.winfo_width())
        height = max(1, self.canvas.winfo_height())

        # Base background.
        self.canvas.delete("background")
        self.canvas.create_rectangle(
            0, 0, width, height,
            fill=self.theme["bg"],
            outline="",
            tags="background"
        )

        # Large soft accent areas.
        primary = self.theme["primary"]
        secondary = "#a855f7"

        self.canvas.create_oval(
            -width * 0.25,
            -height * 0.35,
            width * 0.65,
            height * 0.55,
            fill=self._blend(self.theme["bg"], primary, 0.12),
            outline="",
            tags="background"
        )

        self.canvas.create_oval(
            width * 0.45,
            height * 0.50,
            width * 1.25,
            height * 1.35,
            fill=self._blend(self.theme["bg"], secondary, 0.10),
            outline="",
            tags="background"
        )

        # Minimal skyline to echo the reference without requiring an image.
        skyline_base = self._blend(
            self.theme["bg"],
            self.theme["muted"],
            0.10
        )

        building_data = [
            (0.00, 0.75, 0.08),
            (0.08, 0.62, 0.06),
            (0.15, 0.70, 0.10),
            (0.26, 0.55, 0.07),
            (0.34, 0.67, 0.09),
            (0.45, 0.49, 0.08),
            (0.55, 0.63, 0.07),
            (0.65, 0.56, 0.10),
            (0.76, 0.68, 0.08),
            (0.86, 0.52, 0.07),
            (0.93, 0.65, 0.09)
        ]

        for index, (x, top, width_ratio) in enumerate(building_data):
            left = width * x
            right = left + width * width_ratio
            top_y = height * top

            self.canvas.create_rectangle(
                left,
                top_y,
                right,
                height,
                fill=skyline_base,
                outline="",
                tags="background"
            )

            # Very subtle windows.
            for row in range(4):
                for col in range(2):
                    wx = left + 8 + col * max(10, width_ratio * width / 3)
                    wy = top_y + 15 + row * 18

                    if wx < right - 4 and wy < height - 10:
                        self.canvas.create_rectangle(
                            wx,
                            wy,
                            wx + 3,
                            wy + 5,
                            fill=self._blend(
                                self.theme["bg"],
                                self.theme["primary"],
                                0.10
                            ),
                            outline="",
                            tags="background"
                        )

        # Bottom translucent ground.
        self.canvas.create_rectangle(
            0,
            height * 0.88,
            width,
            height,
            fill=self._blend(
                self.theme["bg"],
                self.theme["primary"],
                0.05
            ),
            outline="",
            tags="background"
        )

        self.canvas.tag_lower("background")

    def _particle_color(self):
        return self._blend(
            self.theme["surface"],
            self.theme["primary"],
            0.45
        )

    # ============================================================
    # LOGIN CARD
    # ============================================================

    def _create_card(self):
        self.card_width = 430
        self.card_height = 570

        self.card_canvas = tk.Canvas(
            self.canvas,
            width=self.card_width,
            height=self.card_height,
            bg=self.theme["bg"],
            highlightthickness=0,
            bd=0
        )
        self.card_canvas.place(
            relx=0.5,
            rely=self._card_y,
            anchor="center"
        )

        self._draw_rounded_card()

        # Keep the content safely inside the rounded silhouette.
        # The old version placed a rectangular frame too close to the
        # edges, which made the rounded corners look broken.
        self.card_content = tk.Frame(
            self.card_canvas,
            bg=self.theme["primary"]
        )
        self.card_content.place(
            x=34,
            y=30,
            width=self.card_width - 68,
            height=self.card_height - 60
        )

        logo_path = os.path.abspath(
            os.path.join(
                os.path.dirname(__file__),
                os.pardir,
                os.pardir,
                "assets",
                "employee360_logo.png"
            )
        )

        self.logo_photo = tk.PhotoImage(
            master=self.window,
            file=logo_path
        )

        # 256px source -> 128px display.
        factor = max(1, self.logo_photo.width() // 128)
        if factor > 1:
            self.logo_photo = self.logo_photo.subsample(
                factor,
                factor
            )

        self.logo_label = tk.Label(
            self.card_content,
            image=self.logo_photo,
            bg=self.theme["primary"],
            bd=0,
            highlightthickness=0
        )
        self.logo_label.pack(
            pady=(2, 3)
        )

        tk.Label(
            self.card_content,
            text="LOG IN",
            bg=self.theme["primary"],
            fg="white",
            font=("Segoe UI", 25, "bold")
        ).pack(
            pady=(0, 4)
        )

        self.status_label = tk.Label(
            self.card_content,
            text="Sign in to Employee 360",
            bg=self.theme["primary"],
            fg="#e9e4ff",
            font=("Segoe UI", 9)
        )
        self.status_label.pack(
            pady=(0, 25)
        )

    def _draw_rounded_card(self):
        self.card_canvas.delete("all")

        width = self.card_width
        height = self.card_height
        radius = 34

        # Soft shadow, kept slightly offset.
        self._rounded_rectangle(
            self.card_canvas,
            10, 12,
            width - 2, height - 2,
            radius,
            self._blend(
                self.theme["bg"],
                "#000000",
                0.13
            ),
            tags="shadow"
        )

        # Main rounded surface.
        self._rounded_rectangle(
            self.card_canvas,
            0, 0,
            width - 12, height - 12,
            radius,
            self.theme["primary"],
            tags="card"
        )

        # Small accent strip at the bottom. It stays inside the rounded
        # surface and therefore cannot create the old corner artifacts.
        self._rounded_rectangle(
            self.card_canvas,
            24,
            height - 31,
            width - 36,
            height - 20,
            5,
            self.theme["primary2"],
            tags="card"
        )

    def _create_fields(self):
        fields = tk.Frame(
            self.card_content,
            bg=self.theme["primary"]
        )
        fields.pack(
            fill="x",
            padx=32
        )

        self.username_row = self._create_input(
            fields,
            icon="user",
            placeholder="Username"
        )
        self.username = self.username_row["entry"]
        self.username.insert(0, "admin")

        self.password_row = self._create_input(
            fields,
            icon="lock",
            placeholder="Password",
            password=True
        )
        self.password = self.password_row["entry"]
        self.password.insert(0, "1234")

        options = tk.Frame(
            fields,
            bg=self.theme["primary"]
        )
        options.pack(
            fill="x",
            pady=(0, 18)
        )

        self.remember_var = tk.BooleanVar(value=False)

        self.remember = tk.Checkbutton(
            options,
            text="Remember me",
            variable=self.remember_var,
            bg=self.theme["primary"],
            fg="white",
            activebackground=self.theme["primary"],
            activeforeground="white",
            selectcolor=self.theme["primary"],
            highlightthickness=0,
            bd=0,
            font=("Segoe UI", 8),
            cursor="hand2"
        )
        self.remember.pack(side="left")

        self.show_password_var = tk.BooleanVar(value=False)

        self.show_password = tk.Checkbutton(
            options,
            text="Show password",
            variable=self.show_password_var,
            command=self._toggle_password,
            bg=self.theme["primary"],
            fg="white",
            activebackground=self.theme["primary"],
            activeforeground="white",
            selectcolor=self.theme["primary"],
            highlightthickness=0,
            bd=0,
            font=("Segoe UI", 8),
            cursor="hand2"
        )
        self.show_password.pack(side="right")

        self.login_button = tk.Button(
            fields,
            text="Login",
            command=self.login,
            bg="white",
            fg=self.theme["primary2"],
            activebackground="#eef4ff",
            activeforeground=self.theme["primary2"],
            relief="flat",
            bd=0,
            highlightthickness=0,
            font=("Segoe UI", 10, "bold"),
            cursor="hand2",
            padx=40,
            pady=10
        )
        self.login_button.pack(
            pady=(1, 14)
        )

        self.login_button.bind(
            "<Enter>",
            self._button_enter
        )
        self.login_button.bind(
            "<Leave>",
            self._button_leave
        )

        self.forgot = tk.Label(
            fields,
            text="Forgot Password?",
            bg=self.theme["primary"],
            fg="#f3efff",
            font=("Segoe UI", 8),
            cursor="hand2"
        )
        self.forgot.pack(
            pady=(2, 0)
        )

        self.forgot.bind(
            "<Enter>",
            lambda _event: self.forgot.configure(fg="white")
        )
        self.forgot.bind(
            "<Leave>",
            lambda _event: self.forgot.configure(fg="#f3efff")
        )
        self.forgot.bind(
            "<Button-1>",
            lambda _event: messagebox.showinfo(
                "Forgot Password",
                "Please contact the system administrator to reset your password."
            )
        )

        self.hint = tk.Label(
            fields,
            text="Demo login: admin / 1234",
            bg=self.theme["primary"],
            fg="#e8ddff",
            font=("Segoe UI", 7)
        )
        self.hint.pack(
            pady=(12, 0)
        )

    def _create_input(
        self,
        parent,
        icon,
        placeholder,
        password=False
    ):
        # Cleaner field structure: icon + caption + entry + underline.
        # This avoids the crowded/offset appearance of the old fields.
        wrapper = tk.Frame(
            parent,
            bg=self.theme["primary"]
        )
        wrapper.pack(
            fill="x",
            pady=(0, 13)
        )

        icon_canvas = tk.Canvas(
            wrapper,
            width=30,
            height=48,
            bg=self.theme["primary"],
            highlightthickness=0,
            bd=0
        )
        icon_canvas.pack(
            side="left",
            padx=(0, 9),
            pady=(10, 0)
        )

        line_color = "#d8c8ff"

        if icon == "user":
            icon_canvas.create_oval(
                10, 7, 20, 17,
                outline="white",
                width=1.8
            )
            icon_canvas.create_arc(
                5, 18, 25, 37,
                start=0,
                extent=180,
                style="arc",
                outline="white",
                width=1.8
            )
        else:
            icon_canvas.create_arc(
                8, 6, 22, 23,
                start=180,
                extent=180,
                style="arc",
                outline="white",
                width=1.8
            )
            icon_canvas.create_rectangle(
                6, 17, 24, 35,
                outline="white",
                width=1.8
            )
            icon_canvas.create_oval(
                14, 23, 16, 26,
                fill="white",
                outline=""
            )

        entry_area = tk.Frame(
            wrapper,
            bg=self.theme["primary"]
        )
        entry_area.pack(
            side="left",
            fill="x",
            expand=True
        )

        caption = tk.Label(
            entry_area,
            text=placeholder,
            bg=self.theme["primary"],
            fg="#e9e0ff",
            font=("Segoe UI", 8)
        )
        caption.pack(
            anchor="w",
            pady=(0, 1)
        )

        entry = tk.Entry(
            entry_area,
            bg=self.theme["primary"],
            fg="white",
            insertbackground="white",
            selectbackground="white",
            selectforeground=self.theme["primary2"],
            relief="flat",
            bd=0,
            highlightthickness=0,
            font=("Segoe UI", 10)
        )

        if password:
            entry.configure(show="●")

        entry.pack(
            fill="x",
            ipady=4
        )

        underline = tk.Frame(
            entry_area,
            bg=line_color,
            height=1
        )
        underline.pack(
            fill="x"
        )

        def focus_in(_event):
            underline.configure(
                bg="white",
                height=2
            )
            caption.configure(
                fg="white"
            )

        def focus_out(_event):
            underline.configure(
                bg=line_color,
                height=1
            )
            caption.configure(
                fg="#e9e0ff"
            )

        entry.bind(
            "<FocusIn>",
            focus_in
        )
        entry.bind(
            "<FocusOut>",
            focus_out
        )

        return {
            "wrapper": wrapper,
            "entry": entry,
            "underline": underline
        }

    def _bind_events(self):
        self.window.bind(
            "<Return>",
            lambda _event: self.login()
        )

        self.username.bind(
            "<Return>",
            lambda _event: self.password.focus_set()
        )

    def _toggle_password(self):
        if self.show_password_var.get():
            self.password.configure(show="")
        else:
            self.password.configure(show="●")

    def _button_enter(self, _event=None):
        self._button_hover = True
        self._animate_button()

    def _button_leave(self, _event=None):
        self._button_hover = False
        self.login_button.configure(
            bg="white"
        )

    def _animate_button(self, step=0):
        if not self._button_hover:
            return

        # Small visual pulse rather than a large movement.
        if step >= 4:
            return

        colors = [
            "#ffffff",
            "#f8f3ff",
            "#f1e8ff",
            "#f8f3ff",
            "#ffffff"
        ]

        self.login_button.configure(
            bg=colors[step]
        )

        self.window.after(
            35,
            lambda: self._animate_button(step + 1)
        )

    def _animate_background(self):
        if not self.window.winfo_exists():
            return

        self._time += 1

        width = max(
            1,
            self.canvas.winfo_width()
        )
        height = max(
            1,
            self.canvas.winfo_height()
        )

        for particle in self._particles:
            particle["y"] -= particle["speed"]

            if particle["y"] < -0.05:
                particle["y"] = 1.05

            # Gentle horizontal drift makes the motion feel less mechanical.
            x = (
                particle["x"]
                + 0.004 * __import__("math").sin(
                    self._time / 70 + particle["phase"]
                )
            ) * width

            y = particle["y"] * height
            r = particle["radius"]

            self.canvas.coords(
                particle["id"],
                x - r,
                y - r,
                x + r,
                y + r
            )

        self.window.after(
            16,
            self._animate_background
        )

    def _animate_card(self, step=0):
        # Smoother 60-FPS-style entrance.
        duration = 34

        if step >= duration:
            self.card_canvas.place_configure(
                relx=0.5,
                rely=0.54
            )
            return

        progress = step / duration
        eased = 1 - (1 - progress) ** 3

        start_y = 0.61
        end_y = 0.54

        y = start_y + (
            end_y - start_y
        ) * eased

        self.card_canvas.place_configure(
            relx=0.5,
            rely=y
        )

        self.window.after(
            16,
            lambda: self._animate_card(step + 1)
        )

    def _pulse_logo(self, step=0):
        if not self.window.winfo_exists():
            return

        import math

        # The branded logo is a PhotoImage/Label, so animate its position
        # subtly instead of trying to resize Canvas vector objects.
        offset = int(
            round(
                2 * math.sin(step / 18)
            )
        )

        if hasattr(self, "logo_label"):
            self.logo_label.pack_configure(
                pady=(2 + max(0, offset), 3 + max(0, -offset))
            )

        self.window.after(
            16,
            lambda: self._pulse_logo(step + 1)
        )


    def login(self):
        username = self.username.get().strip()
        password = self.password.get().strip()

        if username == "admin" and password == "1234":
            self.status_label.configure(
                text="Login successful • Opening dashboard...",
                fg="#ffffff"
            )
            self._disable_inputs()
            self.animate_out()

        else:
            self.status_label.configure(
                text="Invalid username or password",
                fg="#ffe1e1"
            )
            self.shake()

    def _disable_inputs(self):
        self.username.configure(
            state="disabled"
        )
        self.password.configure(
            state="disabled"
        )
        self.login_button.configure(
            state="disabled"
        )

    def shake(self, count=0):
        if count >= 10:
            self.card_canvas.place_configure(
                relx=0.5
            )
            return

        offset = -0.012 if count % 2 == 0 else 0.012

        self.card_canvas.place_configure(
            relx=0.5 + offset
        )

        self.window.after(
            30,
            lambda: self.shake(count + 1)
        )

    def animate_out(self, step=0):
        # Smooth upward exit.
        if step < 18:
            progress = step / 18
            eased = progress * progress

            y = 0.54 - 0.12 * eased

            self.card_canvas.place_configure(
                relx=0.5,
                rely=y
            )

            self.window.after(
                18,
                lambda: self.animate_out(step + 1)
            )
        else:
            self.window.destroy()
            self.app.open_dashboard()

    # ============================================================
    # RESPONSIVE RESIZE
    # ============================================================

    def _on_resize(self, event):
        if event.widget is not self.window:
            return

        # Redraw the background at the actual window size. The original
        # version calculated the background while the canvas was only 1x1,
        # so parts of the background could remain blank after resizing.
        self._draw_background()

        # Restore the particle positions after the background redraw.
        # Their coordinates are recalculated on the next animation frame.
        self.card_canvas.place_configure(
            relx=0.5,
            rely=0.54
        )

    def _hex_rgb(value):
        value = value.lstrip("#")

        if len(value) == 3:
            value = "".join(ch * 2 for ch in value)

        return (
            int(value[0:2], 16),
            int(value[2:4], 16),
            int(value[4:6], 16)
        )

    @classmethod
    def _mix_hex(cls, first, second, ratio):
        ratio = max(0.0, min(1.0, ratio))

        a = cls._hex_rgb(first)
        b = cls._hex_rgb(second)

        rgb = tuple(
            int(a[i] + (b[i] - a[i]) * ratio)
            for i in range(3)
        )

        return "#{:02x}{:02x}{:02x}".format(*rgb)

    @classmethod
    def _blend(cls, base, accent, amount):
        return cls._mix_hex(
            base,
            accent,
            max(0.0, min(1.0, amount))
        )

    @staticmethod
    def _rounded_rectangle(
        canvas,
        x1,
        y1,
        x2,
        y2,
        radius,
        fill,
        tags=None
    ):
        canvas.create_rectangle(
            x1 + radius,
            y1,
            x2 - radius,
            y2,
            fill=fill,
            outline="",
            tags=tags
        )

        canvas.create_rectangle(
            x1,
            y1 + radius,
            x2,
            y2 - radius,
            fill=fill,
            outline="",
            tags=tags
        )

        canvas.create_oval(
            x1,
            y1,
            x1 + radius * 2,
            y1 + radius * 2,
            fill=fill,
            outline="",
            tags=tags
        )

        canvas.create_oval(
            x2 - radius * 2,
            y1,
            x2,
            y1 + radius * 2,
            fill=fill,
            outline="",
            tags=tags
        )

        canvas.create_oval(
            x1,
            y2 - radius * 2,
            x1 + radius * 2,
            y2,
            fill=fill,
            outline="",
            tags=tags
        )

        canvas.create_oval(
            x2 - radius * 2,
            y2 - radius * 2,
            x2,
            y2,
            fill=fill,
            outline="",
            tags=tags
        )
