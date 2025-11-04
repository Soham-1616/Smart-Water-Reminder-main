import os
import tkinter as tk
from tkinter import ttk
from ui.view_history import ViewHistoryWindow
from ui.custom_widgets import RoundedButton, center_window
from ui.student_window import StudentWindow
from ui.farmer_window import FarmerWindow

class SmartWaterReminderApp:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("Smart Water Reminder")
        self.root.configure(bg="#E6F0FA")
        #center_window(self.root, 680, 420)
        center_window(self.root, 720, 550)
        self.root.resizable(False, False)
        self._apply_ttk_style()
        self._build_main_ui()

    def _apply_ttk_style(self):
        style = ttk.Style()
        try:
            style.theme_use("clam")
        except:
            pass
        style.configure("TLabel", background= 'white', foreground="#0F2A4A", font=("Segoe UI", 11))
        style.configure("TRadiobutton", background="#E6F0FA", foreground="#0F2A4A", font=("Segoe UI", 10))

    def _build_main_ui(self):
        container = tk.Frame(self.root, bg="#E6F0FA")
        container.pack(fill="both", expand=True)

        inner = tk.Frame(container, bg="#E6F0FA")

        inner.place(relx=0.5, rely=0.5, anchor="center")
# Water Logo
        logo_path = os.path.join("assets", "water_icon.png")
        logo = tk.PhotoImage(file=logo_path)
        tk.Label(inner, image=logo, bg="#E6F0FA").grid(row=0, column=0, columnspan=2)
        inner.logo_ref = logo  # prevent garbage collection


        tk.Label(inner, text="Welcome to Smart Water Reminder",
                 font=("Segoe UI", 22, "bold"), bg="#E6F0FA", fg="#0F2A4A").grid(row=0, column=0, columnspan=2, pady=20)

        RoundedButton(inner, text="Student Module", command=self.open_student,
                      width=260, height=64, bg_color="#4C89FF", hover_color="#3B72D9").grid(row=1, column=0, padx=16)
        RoundedButton(inner, text="Farmer Module", command=self.open_farmer,
                      width=260, height=64, bg_color="#00A78E", hover_color="#008D78").grid(row=1, column=1, padx=16)
        
        # project Name and credits section
        footer = tk.Label(
            self.root,
            text="Developed by Tejas Patil and Soham Patil | Smart Water Reminder 💧 |",
            bg="#E6F0FA",
            fg="#0F2A4A",
            font=("Segoe UI", 9, "italic")
        )
        footer.pack(side="bottom", pady=10)

        RoundedButton(inner, text="View History", command=self.open_history,
              width=260, height=64, bg_color="#6C63FF", hover_color="#5A52E0").grid(row=2, column=0, columnspan=2, pady=20)

    def open_student(self):
        StudentWindow(self.root)

    def open_farmer(self):
        FarmerWindow(self.root)

    def open_history(self):
        ViewHistoryWindow(self.root)


    def run(self):
        self.root.mainloop()
