import requests
from geopy.geocoders import Nominatim
from datetime import datetime as dt
from datetime import timedelta,timezone
import os

API_KEY = os.environ["OPENWEATHER_API_KEY"]
URL = "https://api.openweathermap.org/data/2.5/weather"

class GetWeather:
    def __init__(self,city):
        self.city = city
        self.lat, self.long = self.get_coordinates(self.city)
        response = requests.get(URL,params={"lat":self.lat,"lon":self.long,"appid":API_KEY,"units":"imperial"},timeout=10)
        response.raise_for_status()
        self.weather = response.json()
        self.weather_main, self.weather_description = self.get_weather_conditions()
        
        (
            self.current_temp,
            self.current_min_temp,
            self.current_max_temp,
            self.current_feels_like_temp
        ) = self.get_temperatures_min_max_avg_feelslike()
        
        self.sunrise = self.convert_utc(self.weather.get("sys",{}).get("sunrise",""))
        self.sunset = self.convert_utc(self.weather.get("sys",{}).get("sunset",""))

    def get_coordinates(self,city):    
        geolocator = Nominatim(user_agent="location_checker")
        location = geolocator.geocode(city,exactly_one=False)
        if not location:
            raise ValueError(f"No location found for {self.city}")
        if len(location) > 1:
            for x in location:
                print(x)
            user_specify = input("Please specify city:")
            location = geolocator.geocode(user_specify)
            if not location:
                raise ValueError(f"No location found for {self.city}")
        else:
            location = location[0]
        return location.latitude, location.longitude

    def convert_utc(self,time):
        timezone_offset = int(self.weather.get("timezone",{}))
        convert_int = int(time)
        target_offset = timezone(timedelta(seconds = (timezone_offset)))
        converted_time = dt.fromtimestamp(convert_int,tz = (target_offset))
        formatted_time = converted_time.strftime("%I:%M %p %Z")
        return formatted_time

    def get_weather_conditions(self):
        return self.weather.get("weather",{})[0].get("main",""),self.weather.get("weather",{})[0].get("description","")

    def get_temperatures_min_max_avg_feelslike(self):
            feels_like = self.weather.get("main",{}).get("feels_like","")
            avg_temp = self.weather.get("main",{}).get("temp","")
            min_temp = self.weather.get("main",{}).get("temp_min","")
            max_temp = self.weather.get("main",{}).get("temp_max","")
            return avg_temp,min_temp,max_temp,feels_like
if __name__ == "__main__":
    pass
    