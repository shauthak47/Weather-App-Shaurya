#Basic start of my weather program, definetly want to add a better output system, storage of json api data, just more organized intuitive design    
# Figure out how t oconvert json sunrise and sunset to EST or the timezone of the place
#Changed the weather into a class and simplified code, I want to see how I can make an interface. What is a ui being used right now and use it
import requests
from GetWeather import GetWeather
import tkinter as tk

class WeatherApp(tk.Tk):
    def __init__(self):
        super().__init__()

        self.title("Weather App")
        self.geometry("400x300")
        
if __name__ == '__main__':
    # get_city = input("What city or place do you want the weather of?. ")
    # try:
    #     weather_user = GetWeather(get_city)
    # except requests.exceptions.Timeout:
    #     #If weather request does not recieve data or takes too long to recieve data it throws this exception
    #     print("Weather server took too long to recieve data, please try again later.")
    # except requests.exceptions.ConnectionError:
    #     print("Could not establish a stable connection, please check internet connect or try again later.")
    # except requests.exceptions.HTTPError as e:
    #     print(f"Weather service returned error {e.response.status_code}.")
    # except requests.exceptions.RequestException:
    #     print("The weather request failed.")
    # else:
    #     get_city = get_city.title()
    #     print(f"{get_city}:")
    #     print(f"Current conditions: {weather_user.weather_main} ({weather_user.weather_description})")
    #     print(f"Temps of: \n\t Current Temp {weather_user.current_temp}F\n\t Current Low {weather_user.current_min_temp}F\n\t Current High {weather_user.current_max_temp}F\n\t Currently Feels Like {weather_user.current_feels_like_temp}F")
    #     print(f"Sunrise: {weather_user.sunrise}\nSunset: {weather_user.sunset}")
    app = WeatherApp()
    app.mainloop()