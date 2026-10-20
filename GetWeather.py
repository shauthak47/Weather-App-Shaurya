import requests
from geopy.geocoders import Nominatim
from datetime import datetime as dt
from datetime import timedelta,timezone
from zoneinfo import ZoneInfo
import os

API_KEY = os.environ["OPENWEATHER_API_KEY"]
URL = "https://api.openweathermap.org/data/2.5/weather"

class GetWeather:
    #Split consructors into methods that return the code, makes more sense and makes the code more readable.
    def __init__(self,city):
        self.city = city
        self.lat, self.long = self.get_coordinates(self.city)
        
        self.weather = requests.get(URL,params={"lat":self.lat,"lon":self.long,"appid":API_KEY}).json()
        self.weather_main = self.get_weather_conditions()[0]
        self.weather_description = self.get_weather_conditions()[1]
        
        self.current_avg_temp = self.get_temperatures_min_max_avg_feelslike()[0]
        self.current_min_temp = self.get_temperatures_min_max_avg_feelslike()[1]
        self.current_max_temp = self.get_temperatures_min_max_avg_feelslike()[2]
        self.current_feels_like_temp = self.get_temperatures_min_max_avg_feelslike()[3]
        
        self.sunrise = self.convert_utc(self.weather.get("sys",{}).get("sunrise",""))
        self.sunset = self.convert_utc(self.weather.get("sys",{}).get("sunset",""))

    def get_coordinates(self,city):    
        geolocator = Nominatim(user_agent="location_checker")
        location = geolocator.geocode(city)
        return location.latitude, location.longitude

    def to_fahrenheit (self,temp):
        return (temp - 273.15) * 9/5 + 32

    def convert_utc(self,time):
        # TODO next time:
        # Adjust sunrise and sunset to the selected city's local timezone.
        # Check for multiple cities with the same name when resolving coordinates,
        # and use state/country details to select the intended city and timezone.
        timezone_offset = int(self.weather.get("timezone",{}))
        convert_int = int(time)
        #ERROR IN TIME CONVERSION, for cities with minutes in conversion, it is rounding down, fix it!
        target_offset = timezone(timedelta(hours = (timezone_offset/3600)))
        converted_time = dt.fromtimestamp(convert_int,tz = target_offset)
        formatted_time = converted_time.strftime("%I:%M %p %Z")
        return formatted_time

    def get_weather_conditions(self):
        return self.weather.get("weather",{})[0].get("main",""),self.weather.get("weather",{})[0].get("description","")
    
    def get_temperatures_min_max_avg_feelslike(self):
        feels_like = f"{self.to_fahrenheit(self.weather.get("main",{}).get("feels_like","")):.1f}"
        avg_temp = f"{self.to_fahrenheit(self.weather.get("main",{}).get("temp","")):.1f}"
        min_temp = f"{self.to_fahrenheit(self.weather.get("main",{}).get("temp_min","")):.1f}"
        max_temp = f"{self.to_fahrenheit(self.weather.get("main",{}).get("temp_max","")):.1f}"
        return avg_temp,min_temp,max_temp,feels_like
        
if __name__ == "__main__":
    test_weather = GetWeather("Glastonbury")
    print(test_weather.sunrise)
