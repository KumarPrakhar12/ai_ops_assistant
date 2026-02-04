import os
import requests

WEATHER_API_KEY = os.getenv("WEATHER_API_KEY")

class WeatherTool:
    @staticmethod
    def get_current_weather(city):
        """
        Fetch current weather for a city using OpenWeatherMap API.
        """
        url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={WEATHER_API_KEY}&units=metric"
        res = requests.get(url)
        if res.status_code == 200:
            data = res.json()
            return {"city": city, "temperature": data["main"]["temp"], "description": data["weather"][0]["description"]}
        return {"city": city, "error": "Unable to fetch weather"}
