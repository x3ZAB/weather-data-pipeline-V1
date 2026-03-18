import requests

def get_weather():
    url = "https://api.open-meteo.com/v1/forecast?latitude=52.52&longitude=13.41&hourly=temperature_2m,rain,apparent_temperature,snowfall,visibility,weather_code&timezone=Africa%2FCairo"
    response = requests.get(url)
    return response.json()