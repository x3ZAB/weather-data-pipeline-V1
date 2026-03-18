import sqlite3

def load_weather(data_list):
    conn = sqlite3.connect("weather.db")
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS weather (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            temperature REAL,
            rain REAL,
            apparent_temperature REAL,
            visibility REAL,
            weathercode INTEGER,
            time TEXT
        )
    """)

    for data in data_list:
        cursor.execute("""
            INSERT INTO weather (temperature, rain, apparent_temperature, visibility, weathercode, time)
            VALUES (?, ?, ?, ?, ?, ?)
        """, (
            data["temperature"],
            data["rain"],
            data["apparent_temperature"],
            data["visibility"],
            data["weathercode"],
            data["time"]
        ))

    conn.commit()
    conn.close()