"""Lab 2.2: query parameters with a real, key-free weather API (Open-Meteo).

Run:  python weather.py                 (New York City)
      python weather.py 41.13 -73.79    (any latitude and longitude, here Pleasantville)
"""
import sys

import requests

latitude = float(sys.argv[1]) if len(sys.argv) > 2 else 40.71
longitude = float(sys.argv[2]) if len(sys.argv) > 2 else -74.01

params = {                        # requests turns this dict into ?latitude=...&longitude=...
    "latitude": latitude,
    "longitude": longitude,
    "current": "temperature_2m,wind_speed_10m",
    "daily": "temperature_2m_max,temperature_2m_min,precipitation_probability_max",
    "temperature_unit": "fahrenheit",
    "wind_speed_unit": "mph",
    "timezone": "America/New_York",
    "forecast_days": 3,
}
response = requests.get("https://api.open-meteo.com/v1/forecast", params=params, timeout=10)
print("Request URL:", response.url)
response.raise_for_status()
data = response.json()

now = data["current"]
print(f"\nNow ({now['time']}): {now['temperature_2m']} °F, wind {now['wind_speed_10m']} mph")

daily = data["daily"]
print("\nDate         Low    High   Rain chance")
for day, low, high, rain in zip(daily["time"], daily["temperature_2m_min"],
                                daily["temperature_2m_max"], daily["precipitation_probability_max"]):
    print(f"{day}   {low:5.1f}  {high:5.1f}   {rain:3d} %")
