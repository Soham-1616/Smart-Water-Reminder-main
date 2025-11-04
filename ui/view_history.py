import tkinter as tk
from tkinter import ttk, messagebox
from database.db_operations import fetch_reminders
from database.db_connection import create_connection
from ui.custom_widgets import RoundedButton, center_window

class ViewHistoryWindow(tk.Toplevel):
    def __init__(self, master):
        super().__init__(master)
        self.title("View History")
        self.configure(bg="#E6F0FA")
        center_window(self, 700, 500)
        self.resizable(False, False)

        tk.Label(self, text="📊 History Viewer", font=("Segoe UI", 16, "bold"),
                 bg="#E6F0FA", fg="#0F2A4A").pack(pady=12)

        # Buttons frame
        button_frame = tk.Frame(self, bg="#E6F0FA")
        button_frame.pack(pady=8)
        RoundedButton(button_frame, text="Show Reminders", command=self.show_reminders,
                      width=180, height=45, bg_color="#00A78E", hover_color="#008D78").grid(row=0, column=0, padx=8)
        RoundedButton(button_frame, text="Show Weather Logs", command=self.show_weather_logs,
                      width=180, height=45, bg_color="#4C89FF", hover_color="#3B72D9").grid(row=0, column=1, padx=8)

        # Table
        self.tree = ttk.Treeview(self, show="headings")
        self.tree.pack(fill="both", expand=True, padx=16, pady=10)

        style = ttk.Style()
        style.configure("Treeview", font=("Segoe UI", 10), rowheight=28)
        style.configure("Treeview.Heading", font=("Segoe UI", 11, "bold"))

    # ===== Show Reminders =====
    def show_reminders(self):
        for i in self.tree.get_children():
            self.tree.delete(i)

        conn = create_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT reminder_id, user_id, reminder_type, reminder_time, status FROM reminders")
        rows = cursor.fetchall()

        self.tree["columns"] = ("ID", "User ID", "Type", "Time", "Status")
        for col in self.tree["columns"]:
            self.tree.heading(col, text=col)
            self.tree.column(col, width=130, anchor="center")

        for row in rows:
            self.tree.insert("", "end", values=row)

        conn.close()

    # Show Weather Logs
    def show_weather_logs(self):
        for i in self.tree.get_children():
            self.tree.delete(i)

        conn = create_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT log_id, city, temperature, humidity, weather_condition, checked_at FROM weather_logs")
        rows = cursor.fetchall()

        self.tree["columns"] = ("ID", "City", "Temp (°C)", "Humidity (%)", "Condition", "Checked At")
        for col in self.tree["columns"]:
            self.tree.heading(col, text=col)
            self.tree.column(col, width=120, anchor="center")

        for row in rows:
            self.tree.insert("", "end", values=row)

        conn.close()
