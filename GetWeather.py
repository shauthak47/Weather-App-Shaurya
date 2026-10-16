import requests
import json
from geopy.geocoders import Nominatim
from datetime import datetime as dt
from zoneinfo import ZoneInfo

API_KEY = "aa458b0d75449b98935622ac732b1cc1"
URL = "https://api.openweathermap.org/data/2.5/weather"

class GetWeather:
    #Split consructors into methods that return the code, makes more sense and makes the code more readable.
    def __init__(self,city):
        self.city = city
        self.lat, self.long = self.get_lat_long(self.city)
        self.weather = requests.get(URL,params={"lat":self.lat,"lon":self.long,"appid":API_KEY}).json()
        self.weather_description = self.weather.get("weather",{})[0].get("description","")
        self.avg_temp = f"{self.to_fahrenheit(self.weather.get("main",{}).get("temp","")):.1f}"
        self.min_temp = f"{self.to_fahrenheit(self.weather.get("main",{}).get("temp_min","")):.1f}"
        self.max_temp = f"{self.to_fahrenheit(self.weather.get("main",{}).get("temp_max","")):.1f}"
        self.feels_like_temp = f"{self.to_fahrenheit(self.weather.get("main",{}).get("feels_like","")):.1f}"
        self.sunrise = self.convert_utc(self.weather.get("sys",{}).get("sunrise",""))
        self.sunset = self.convert_utc(self.weather.get("sys",{}).get("sunset",""))

    def get_lat_long(self,city):    
        geolocator = Nominatim(user_agent="location_checker")
        location = geolocator.geocode(city)
        return location.latitude, location.longitude

    def to_fahrenheit (self,temp):
        return (temp - 273.15) * 9/5 + 32

    def convert_utc(self,time):
        convert_int = int(time)
        converted_time = dt.fromtimestamp(convert_int,ZoneInfo("America/New_York"))
        formatted_time = converted_time.strftime("%I:%M %p %Z")
        return formatted_time

    def weather_conditions (self):
        self.weather.get("weather",{})[0].get("main","")
        
if __name__ == "__main__":
    test_weather = GetWeather("Glastonbury")
    print(test_weather.sunrise)