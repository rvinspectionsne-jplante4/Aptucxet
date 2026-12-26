import requests

API_KEY = "8f10ff84063814e81cf1e4f3a5d728d4"
BASE_URL = "https://api.openweathermap.org/data/2.5/weather"

def fetch_weather(city):
    request_url = BASE_URL + "?q=" + city + "&appid=" + API_KEY
    response = requests.get(request_url)
    if response.status_code == 200:
        data = response.json()
    else:
        print("Bad weather data")

    return data