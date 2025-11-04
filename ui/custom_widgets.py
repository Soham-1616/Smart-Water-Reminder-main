# RoundedButton + helper functions

import tkinter as tk

class RoundedButton(tk.Canvas):
    def __init__(self, master, text, command=None, width=260, height=60,
                 corner_radius=20, bg_color="#4C89FF", hover_color="#3B72D9",
                 text_color="white", font=("Segoe UI", 12, "bold"), **kwargs):
        super().__init__(master, width=width, height=height,
                         highlightthickness=0, bg=self._get_parent_bg(master), **kwargs)
        self.command = command
        self.text = text
        self.normal_color = bg_color
        self.hover_color = hover_color
        self.text_color = text_color
        self.corner_radius = corner_radius
        self.font = font
        self._draw_button(self.normal_color)
        self._bind_events()

    def _get_parent_bg(self, widget):
        try:
            return widget["bg"]
        except Exception:
            return "#FFFFFF"

    def _round_rect(self, x1, y1, x2, y2, r, **kwargs):
        points = [
            x1 + r, y1, x2 - r, y1, x2, y1, x2, y1 + r,
            x2, y2 - r, x2, y2, x2 - r, y2, x1 + r, y2,
            x1, y2, x1, y2 - r, x1, y1 + r, x1, y1,
        ]
        return self.create_polygon(points, smooth=True, **kwargs)

    def _draw_button(self, color):
        self.delete("all")
        w, h = int(self["width"]), int(self["height"])
        r = min(self.corner_radius, min(w, h) // 2)
        self._round_rect(2, 2, w - 2, h - 2, r, fill=color, outline="")
        self.create_text(w // 2, h // 2, text=self.text, fill=self.text_color, font=self.font)

    def _bind_events(self):
        self.bind("<Enter>", lambda e: self._draw_button(self.hover_color))
        self.bind("<Leave>", lambda e: self._draw_button(self.normal_color))
        self.bind("<Button-1>", lambda e: self.command() if callable(self.command) else None)
        self.configure(cursor="hand2")


def center_window(window, width, height):
    window.update_idletasks()
    screen_width = window.winfo_screenwidth()
    screen_height = window.winfo_screenheight()
    x = (screen_width // 2) - (width // 2)
    y = (screen_height // 2) - (height // 2)
    window.geometry(f"{width}x{height}+{x}+{y}")
