import requests
import os
from dotenv import load_dotenv

load_dotenv()

class WeatherReporter:

    def __init__(self):
        
        self.api_key=os.getenv("weather_api_key")

        self.city_name=""

        self.city_data={}
# ====================Get City======================
    def get_city(self):
        
        url="https://api.openweathermap.org/data/2.5/weather"

        params={
            "q":self.city_name,
            "appid":self.api_key,
            "units":"metric"

        }

        response=requests.get(
            url,
            params=params,
            timeout=5

        )

        if response.status_code==200:

            self.city_data = response.json()

            return True
        
        return False
# =====================display city report=========================
    def display_city(self):

        data=self.city_data

        print("========================WEATHER REPORTER==============================")

        print(f"City Name:{data.get("name")}\n")
        print(f"Humidity:{data.get("main",{}).get("humidity")}\n")
        print(f"Temperature:{data.get("main",{}).get("temp")}\n")
        print(f"Feels_like:{data.get("main",{}).get("feels_like")}\n")        
        print(f"Wind Speed:{data.get("wind",{}).get("speed")}\n")
        print(f"Discription:{data["weather"][0]["description"]}\n")
        print(f"Pressure:{data.get("main",{}).get("pressure")}\n")

# =====================save report===================
    def save_report(self):

        data=self.city_data

        with open("Weather_reporter.txt","a",encoding="utf-8") as file:
            file.write("==========================WEATHER REPORTER==================\n\n")


            file.write(f"City Name: {data.get("name")}\n")
            file.write(f"Discription: {data["weather"][0]["description"]}\n")
            file.write(f"Pressure: {data.get("main",{}).get("pressure")}\n")
            file.write(f"Temperature:{data.get("main",{}).get("temp")}\n")
            file.write(f"Humidity: {data.get("main",{}).get("humidity")}\n")
            file.write(f"Wind Speed: {data.get("wind",{}).get("speed")}\n")
            file.write(f"Feels Like: {data.get("main",{}).get("feels_like")}\n")
            file.write("*"*70)

# =====================save history======================
    def save_history(self):
        with open("history.txt","a") as file:
            file.write(f"{self.city_name}\n")

# ======================run========================
    def run(self):

        self.city_name=input("Enter city name:")

        try:

            if self.get_city():
                self.display_city()
                self.save_report()
                print("Report saved sucessfully")

                self.save_history()
        
        except requests.exceptions.Timeout:
            print("Request Timed out")

        except requests.ConnectionError:
            print("Internent connection problem")    

        except Exception as e:
            print("Error:",e)    




reporter=WeatherReporter()
reporter.run()



