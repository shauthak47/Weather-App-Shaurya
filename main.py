#Basic start of my weather program, definetly want to add a better output system, storage of json api data, just more organized intuitive design    
# Figure out how t oconvert json sunrise and sunset to EST or the timezone of the place
#Changed the weather into a class and simplified code, I want to see how I can make an interface. What is a ui being used right now and use it

from GetWeather import GetWeather

if __name__ == '__main__':
    get_city = input("What city or place do you want the weather of?. ")
    weather_user = GetWeather(get_city)
    get_city = get_city.title()
    print(f"{get_city}:")
    print(f"Current conditions: {weather_user.weather_main} ({weather_user.weather_description})")
    print(f"Temps of: \n\t Current Temp {weather_user.current_avg_temp}F\n\t Current Low {weather_user.current_min_temp}F\n\t Current High {weather_user.current_max_temp}F\n\t Currently Feels Like {weather_user.current_feels_like_temp}F")
    print(f"Sunrise: {weather_user.sunrise}\nSunset: {weather_user.sunset}")