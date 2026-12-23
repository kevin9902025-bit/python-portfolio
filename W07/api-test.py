import requests
 
url = "https://api.open-meteo.com/v1/forecast"
params = {
    "latitude": 10.860978036001562,
    "longitude": 106.78832790532681,
    "current": (
        "temperature_2m,"
        "relative_humidity_2m,"
        "apparent_temperature,"
        "wind_speed_10m"
    ),
    "timezone": "Asia/Taipei"
}


response = requests.get(url, params=params)
data = response.json()