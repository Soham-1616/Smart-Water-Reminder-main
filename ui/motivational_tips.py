import tkinter as tk
import random
from ui.custom_widgets import RoundedButton, center_window


class MotivationalTipsWindow(tk.Toplevel):
    def __init__(self, master, mode="Student"):
        super().__init__(master)
        self.title("Motivational Tips")
        self.configure(bg="#E6F0FA")
        center_window(self, 420, 320)
        self.resizable(False, False)
        self.mode = mode

        # Title
        tk.Label(self, text="💧 Stay Motivated!", font=("Segoe UI", 16, "bold"),
                 bg="#E6F0FA", fg="#0F2A4A").pack(pady=(10, 8))

        # Tip label
        self.tip_label = tk.Label(self, text="", wraplength=360, justify="center",
                                  font=("Segoe UI", 12), bg="#E6F0FA", fg="#333")
        self.tip_label.pack(pady=20)

        # Buttons
        RoundedButton(self, text="Next Tip", command=self.show_random_tip,
                      width=160, height=50, bg_color="#4C89FF", hover_color="#3B72D9").pack(pady=10)
        RoundedButton(self, text="Close", command=self.destroy,
                      width=120, height=50, bg_color="#9E9E9E", hover_color="#7A7A7A").pack(pady=4)

        # Show first tip
        self.show_random_tip()

    def show_random_tip(self):
        if self.mode == "Student":
            tips = [
                "Hydration = Focus 💧",
                "Drink water — your brain loves it 🧠",
                "Healthy habits start with a sip 🥤",
                "Water now, energy later ⚡"
            ]
        else:
            tips = [
                "Your plants will thank you 🌱",
                "A farmer’s best friend is timely irrigation 🚿",
                "Hydrated soil, happy crops 🌾",
                "Feed your plants, feed your planet 🌍"
            ]
        self.tip_label.config(text=random.choice(tips))
