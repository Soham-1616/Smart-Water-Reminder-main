from database.db_operations import insert_user, insert_reminder, insert_weather_log, fetch_reminders
from datetime import datetime

# 1️⃣ Add a test user
insert_user("Tejas Patil", "Student", 22, "tejas@example.com", "Pune")

# 2️⃣ Add a reminder for that user (assume ID = 1)
insert_reminder(1, "Drink Water", datetime.now())

# 3️⃣ Add a weather log
insert_weather_log("Pune", 30.5, 70, "Sunny Day")

# 4️⃣ Fetch and print reminders
reminders = fetch_reminders(1)
print(reminders)
