import tkinter as tk
from tkinter import messagebox
from ui.custom_widgets import RoundedButton, center_window
from backend.weather_api import get_weather_data


class WeatherWindow(tk.Toplevel):
    def __init__(self, master, location="Unknown"):
        super().__init__(master)
        self.title("Live Weather Information")
        self.configure(bg="#E6F0FA")
        center_window(self, 420, 320)
        self.resizable(False, False)
        self.location = location

        # Title
        tk.Label(self, text="🌤 Weather Report", font=("Segoe UI", 16, "bold"),
                 bg="#E6F0FA", fg="#0F2A4A").pack(pady=(10, 8))

        # Location label
        self.location_label = tk.Label(self, text=f"Location: {self.location}",
                                       font=("Segoe UI", 12), bg="#E6F0FA", fg="#333")
        self.location_label.pack(pady=(0, 12))

        # Weather info label
        self.weather_label = tk.Label(self, text="Fetching weather data...",
                                      font=("Segoe UI", 12), bg="#E6F0FA", fg="#0F2A4A")
        self.weather_label.pack(pady=(8, 20))

        # Buttons
        btn_frame = tk.Frame(self, bg="#E6F0FA")
        btn_frame.pack(pady=10)

        RoundedButton(btn_frame, text="🔄 Refresh", command=self.update_weather,
                      width=160, height=50, bg_color="#4C89FF", hover_color="#3B72D9").grid(row=0, column=0, padx=8)
        RoundedButton(btn_frame, text="Close", command=self.destroy,
                      width=120, height=50, bg_color="#9E9E9E", hover_color="#7A7A7A").grid(row=0, column=1, padx=8)

        # Initial weather update
        self.update_weather()

    def update_weather(self):
        try:
            data = get_weather_data(self.location)
            temp = data.get("temperature", "--")
            humidity = data.get("humidity", "--")
            msg = f"🌡 Temperature: {temp}°C\n💧 Humidity: {humidity}%"
            self.weather_label.config(text=msg)
        except Exception as e:
            messagebox.showerror("Error", f"Failed to fetch weather data.\n{e}")
