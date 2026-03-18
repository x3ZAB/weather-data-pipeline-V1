from Extract import get_weather
from Transform import transform
from Load import load_weather

data = get_weather()
cleaned_data = transform(data)
load_weather(cleaned_data)



