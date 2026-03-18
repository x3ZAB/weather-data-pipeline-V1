def transform(data):
    hourly = data["hourly"]
    results = []

    for i in range(len(hourly["time"])):
        row = {
            "temperature": hourly["temperature_2m"][i],
            "rain": hourly["rain"][i],
            "apparent_temperature": hourly["apparent_temperature"][i],
            "visibility": hourly["visibility"][i],
            "weathercode": hourly["weather_code"][i],
            "time": hourly["time"][i]
        }
        results.append(row)

    return results