# 🌦️ Weather Data Pipeline

## 📌 Overview

This project is a simple **ETL (Extract, Transform, Load) pipeline** built using Python.

It extracts weather data from the Open-Meteo API, transforms it into a structured format, and loads it into a SQLite database.

---

## ⚙️ Technologies Used

* Python 🐍
* Requests
* SQLite
* VS Code

---

## 🔄 Pipeline Steps

### 1. Extract

Fetch hourly weather data from the Open-Meteo API.

### 2. Transform

Clean and structure the data into:

* Temperature
* Rain
* Apparent Temperature
* Visibility
* Weather Code
* Time

### 3. Load

Store the processed data into a SQLite database (`weather.db`).

---

## 📁 Project Structure

```
weather_data_pipeline/
│
├── Extract.py
├── Transform.py
├── Load.py
├── Main.py
├── README.md
```

---

## ▶️ How to Run

```bash
python Main.py
```

---

## 📊 Output

* Data is stored in `weather.db`
* Each run inserts multiple rows (hourly weather data)

---

## 🚀 Future Improvements

* Add multiple cities 🌍
* Automate the pipeline (cron jobs) ⏰
* Use PostgreSQL instead of SQLite 🛢️
* Build a dashboard 📊

---

## 👨‍💻 Author

Ahmed

