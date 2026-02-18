# 06 project - weather client
# modules and Global variables
from abc import ABC, abstractmethod
import requests
# import pip._vendor.requests 

# abstract class
class WeatherAbstract(ABC):
    @abstractmethod
    def get_current_weather(self, lat, lon):
        pass



# openweather class
class openWeatherProvider(WeatherAbstract):
    base_url = "https://api.openweathermap.org/data/2.5/weather"
#   API call to get current weather data:   https://api.openweathermap.org/data/2.5/weather?lat={lat}&lon={lon}&appid={API key}
    api_key="8594d17d53636c04d2fadbbdfd1d67c5"

    def __int__(self, api_key):
        self.api_key = api_key
    def get_current_weather(self, lat, lon):
        params = {
            "lat" : lat,
            "lon" : lon,
            "appid" : self.api_key,
            "units" : "metric"
        }
        try:
            response = requests.get(self.base_url,params=params)    #?
            #print(f"response.status_code = {response.status_code}")
            normalized_data = {"temp" : response.json()["main"]["temp"], "humidity": response.json()["main"]["humidity"]}
            #return(str(response.content))
            return normalized_data
            #return response
        except TimeoutError:
            print("openweather connection timeout!")
            pass


# meteor class
class OpenMeteoProvider(WeatherAbstract):
# https://open-meteo.com
# API URL = https://api.open-meteo.com/v1/forecast?latitude=52.52&longitude=13.41&current=temperature_2m,relative_humidity_2m,apparent_temperature,rain,showers,snowfall,precipitation
    base_url = "https://api.open-meteo.com/v1/forecast"
    def get_current_weather(self, lat, lon):
        params = {
            "latitude" : lat,
            "longitude" : lon,
            "current" : "temperature_2m,relative_humidity_2m,rain,showers,snowfall,precipitation"
        }
        try:
            response = requests.get(self.base_url, params = params)
            #return response
            normalized_data = {
                "temp": response.json()["current"]["temperature_2m"], 
                "humidity" : response.json()["current"]["relative_humidity_2m"]
            } 
            #return(str(response.content))
            return(normalized_data)
        except TimeoutError:
            print("OpenMeteo connection timeout!")
            pass




# running the app
def main():
    print("current weather information for location HOME")
    owm = openWeatherProvider()
    print("==OpenWeather==\n" + str(owm.get_current_weather(lat=35.711571, lon=51.362373)))

    omp = OpenMeteoProvider()
    print("==OpenMeteo==\n" + str(omp.get_current_weather(lat=35.711571 ,lon=51.362373)))

# run main
if __name__ == "__main__" :
    main()


