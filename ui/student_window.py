import requests
import tkinter as tk
from database.db_operations import insert_reminder, insert_weather_log
from datetime import datetime
from tkinter import ttk, messagebox
from ui.custom_widgets import RoundedButton, center_window
from ui.weather_window import WeatherWindow
from ui.motivational_tips import MotivationalTipsWindow


class StudentWindow(tk.Toplevel):
    def __init__(self, master):
        super().__init__(master)
        self.title("Student Reminder")
        self.configure(bg="#E6F0FA")
        center_window(self, 500, 530)
        self.resizable(False, False)

        # ===== Main container =====
        container = tk.Frame(self, bg="#E6F0FA")
        container.grid(row=0, column=0, padx=24, pady=24)

        # Title
        tk.Label(container, text="Student Reminder",
                 font=("Segoe UI", 16, "bold"), bg="#E6F0FA", fg="#0F2A4A").grid(
                     row=0, column=0, columnspan=2, pady=(0, 12))

        # Location input
        tk.Label(container, text="Enter your location:",
                 font=("Segoe UI", 12), bg="#E6F0FA", fg="#0F2A4A").grid(
                     row=1, column=0, sticky="w")
        self.location_var = tk.StringVar()
        ttk.Entry(container, textvariable=self.location_var, width=36).grid(
            row=1, column=1, sticky="ew")

        # Reminder Type
        tk.Label(container, text="Reminder type:",
                 font=("Segoe UI", 12), bg="#E6F0FA", fg="#0F2A4A").grid(
                     row=2, column=0, sticky="w", pady=(12, 4))

        self.reminder_type_var = tk.StringVar(value="Drink Water")
        options = tk.Frame(container, bg="#E6F0FA")
        options.grid(row=2, column=1, sticky="w")
        ttk.Radiobutton(options, text="Drink Water", variable=self.reminder_type_var,
                        value="Drink Water").grid(row=0, column=0)
        ttk.Radiobutton(options, text="Custom", variable=self.reminder_type_var,
                        value="Custom").grid(row=0, column=1)

        # Buttons frame
        btns = tk.Frame(container, bg="#E6F0FA")
        btns.grid(row=3, column=0, columnspan=2, pady=20)

        RoundedButton(btns, text="Start Reminder", command=self.start_reminder,
                      width=200, height=50, bg_color="#2E7D32", hover_color="#246428").grid(
                          row=0, column=0, padx=8)
        RoundedButton(btns, text="Back", command=self.destroy,
                      width=140, height=50, bg_color="#9E9E9E", hover_color="#7A7A7A").grid(
                          row=0, column=1)

        # Extra Buttons
        extra_frame = tk.Frame(container, bg="#E6F0FA")
        extra_frame.grid(row=4, column=0, columnspan=2, pady=10)

        RoundedButton(extra_frame, text="Check Weather",
                      command=self.show_weather,
                      width=180, height=45, bg_color="#00A78E", hover_color="#008D78").grid(
                          row=0, column=0, padx=8)

        RoundedButton(extra_frame, text="Motivational Tip",
                      command=lambda: MotivationalTipsWindow(self, "Student"),
                      width=180, height=45, bg_color="#FFB74D", hover_color="#E69A3A").grid(
                          row=0, column=1, padx=8)

        # --- Weather Display Frame (New Section) ---
        self.weather_frame = tk.Frame(container, bg="#D8E8FF", relief="groove", bd=2)
        self.weather_frame.grid(row=5, column=0, columnspan=2, pady=12, ipadx=8, ipady=8)

        tk.Label(self.weather_frame, text="Live Weather Info",
                 font=("Segoe UI", 13, "bold"), bg="#D8E8FF", fg="#0F2A4A").pack(pady=(0, 4))

        # Weather labels (default)
        self.temp_label = tk.Label(self.weather_frame, text="🌡️ Temperature: -- °C",
                                   bg="#D8E8FF", fg="#0F2A4A", font=("Segoe UI", 11, "bold"))
        self.temp_label.pack(pady=2)

        self.humidity_label = tk.Label(self.weather_frame, text="💧 Humidity: -- %",
                                       bg="#D8E8FF", fg="#0F2A4A", font=("Segoe UI", 11, "bold"))
        self.humidity_label.pack(pady=2)

        # ✅ New label for weather condition
        self.condition_label = tk.Label(self.weather_frame, text="☀️ Condition: --",
                                        bg="#D8E8FF", fg="#0F2A4A", font=("Segoe UI", 11, "bold"))
        self.condition_label.pack(pady=2)

        
                # ✅ Smart weather tip label
        self.tip_label = tk.Label(self.weather_frame,
                                text="💡 Weather Tip: --",
                                bg="#D8E8FF", fg="#0F2A4A",
                                font=("Segoe UI", 10, "italic"), wraplength=400, justify="center")
        self.tip_label.pack(pady=(8, 0))

        
        self.updated_label = tk.Label(self.weather_frame,
                              text="⏱️ Last Updated: --",
                              bg="#D8E8FF", fg="#0F2A4A",
                              font=("Segoe UI", 9, "italic"))
        self.updated_label.pack(pady=(6, 0))



    # ===== Fetch Weather =====
    def get_weather(self, city):
        api_key = "1eafb7e02eceac6c1318d452b047903a"  # Replace with your OpenWeatherMap key
        url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}&units=metric"
        try:
            data = requests.get(url).json()
            if data.get("cod") != 200:
                return "N/A", "N/A"
            temp = data["main"]["temp"]
            humidity = data["main"]["humidity"]
            condition = data["weather"][0]["description"].capitalize()

            # ✅ Friendlier condition names
            if "clear" in condition.lower():
                condition = "Sunny Day"
            elif "cloud" in condition.lower():
                condition = "Cloudy"
            elif "rain" in condition.lower():
                condition = "Rainy Weather"
            elif "drizzle" in condition.lower():
                condition = "Light Rain"
            elif "mist" in condition.lower():
                condition = "Light Fog"
            elif "fog" in condition.lower():
                condition = "Foggy"
            elif "haze" in condition.lower():
                condition = "Hazy"
            elif "thunderstorm" in condition.lower():
                condition = "Thunderstorm ⚡"
            elif "snow" in condition.lower():
                condition = "Snowy ❄️"
            elif "wind" in condition.lower():
                condition = "Windy 🌬️"

            return temp, humidity, condition

        except:
            return "N/A", "N/A"
        
    # ===== Smart Tip Generator =====
    def get_weather_tip(self, condition):
        condition = condition.lower()
        if "sunny" in condition or "clear" in condition:
            return "It’s a hot day! ☀️ Stay hydrated and drink more water."
        elif "rain" in condition:
            return "It might rain soon 🌧️ — keep an umbrella handy!"
        elif "cloud" in condition:
            return "Cloudy skies ☁️ — a calm day to relax indoors."
        elif "fog" in condition:
            return "Visibility is low 🌫️ — be cautious when stepping outside."
        elif "wind" in condition:
            return "Windy day 🌬️ — secure lightweight items outdoors."
        elif "thunder" in condition:
            return "Avoid outdoor activities ⚡ until the storm passes!"
        elif "snow" in condition:
            return "Bundle up! ❄️ It’s cold and snowy outside."
        else:
            return "Stay safe and take care 🌍 — weather can change anytime!"


    # ===== Update Weather Frame =====
    def show_weather(self):
        city = self.location_var.get().strip()
        if not city:
            messagebox.showwarning("Warning", "Please enter a city name!")
            return

        temp, humidity , condition = self.get_weather(city)
        if temp == "N/A":
            messagebox.showerror("Error", f"City '{city}' not found or API error.")
        else:
            self.temp_label.config(text=f"🌡️ Temperature: {temp} °C")
            self.humidity_label.config(text=f"💧 Humidity: {humidity} %")
            self.condition_label.config(text=f"☀️ Condition: {condition}")

            current_time = datetime.now().strftime("%I:%M %p")
            self.updated_label.config(text=f"⏱️ Last Updated: {current_time}")
            # ✅ Show a smart tip based on weather condition
            tip = self.get_weather_tip(condition)
            self.tip_label.config(text=f"💡 Weather Tip: {tip}")
      
        self.after(60000, lambda: self.show_weather())  # refresh every 60 sec

        try:
            insert_weather_log(city, temp, humidity, condition)
        except Exception as e:
            print("Error saving weather log:", e)

        

    def start_reminder(self):
        location = self.location_var.get() or "(no location)"
        reminder_type = self.reminder_type_var.get()

        # ✅ Show confirmation popup
        messagebox.showinfo("Reminder", f"Student reminder started for {location}\nType: {reminder_type}")

        # ✅ Save reminder to DB
        try:
            from datetime import datetime
            from database.db_operations import insert_reminder

            user_id = 1  # temporary fixed user (you can link real users later)
            reminder_time = datetime.now()
            insert_reminder(user_id, reminder_type, reminder_time)

            print("✅ Reminder saved successfully to database")

        except Exception as e:
            print("❌ Error saving reminder:", e)
