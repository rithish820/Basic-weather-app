import requests

API_KEY = "your_api_key_here"
BASE_URL = "http://api.openweathermap.org/data/2.5/weather"

def get_weather(city):
    params = {
        "q": city,
        "appid": API_KEY,
        "units": "metric"  # for Celsius
    }
    response = requests.get(BASE_URL, params=params)

    if response.status_code == 200:
        data = response.json()
        city_name = data["name"]
        temp = data["main"]["temp"]
        humidity = data["main"]["humidity"]
        condition = data["weather"][0]["description"]

        print(f"\nWeather in the {city_name}:")
        print(f"🌡️ Temperature is: {temp}°C")
        print(f"💧 Humidity is: {humidity}%")
        print(f"☁️ Condition is: {condition.capitalize()}")
    else:
        print("❌ Error: City not found or invalid API key and give the correct city by usin the map.")

if _name_ == "_main_":
    city = input("Enter city name: ")
    get_weather(city)
