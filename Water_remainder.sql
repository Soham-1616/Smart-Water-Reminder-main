CREATE DATABASE smart_water_reminder;
USE smart_water_reminder;

-- Table for storing user info
CREATE TABLE users (
    user_id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100),
    role ENUM('Student', 'Farmer'),
    age INT,
    email VARCHAR(100),
    city VARCHAR(50),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Table for reminders
CREATE TABLE reminders (
    reminder_id INT AUTO_INCREMENT PRIMARY KEY,
    user_id INT,
    reminder_type VARCHAR(50),
    reminder_time DATETIME,
    status ENUM('Active', 'Completed') DEFAULT 'Active',
    FOREIGN KEY (user_id) REFERENCES users(user_id)
);

-- Table for weather logs
CREATE TABLE weather_logs (
    log_id INT AUTO_INCREMENT PRIMARY KEY,
    city VARCHAR(50),
    temperature FLOAT,
    humidity FLOAT,
    weather_condition VARCHAR(100),
    checked_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);


Select * from weather_logs;

SELECT * FROM reminders;
