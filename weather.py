import requests

# Your API Key from OpenWeatherMap
API_KEY = "148020c461247d137f217b843f55d7ad"


# Function to get weather data
def get_weather(city):

    url = (
        f"https://api.openweathermap.org/data/2.5/weather?"
        f"q={city}&appid={API_KEY}&units=metric"
    )

    try:
        response = requests.get(url)

        # Check if request is successful
        if response.status_code == 200:

            data = response.json()

            return {
                "city": data["name"],
                "temperature": data["main"]["temp"],
                "humidity": data["main"]["humidity"],
                "wind_speed": data["wind"]["speed"],
                "condition": data["weather"][0]["description"]
            }

        else:
            print("\nInvalid city name or API issue.")
            return None

    except requests.exceptions.ConnectionError:
        print("\nNo internet connection.")

    except Exception as e:
        print("\nError:", e)

    return None


# Function to display weather data
def display_weather(weather):

    print("\n------ WEATHER REPORT ------")

    print(f"City         : {weather['city']}")
    print(f"Temperature  : {weather['temperature']} °C")
    print(f"Humidity     : {weather['humidity']} %")
    print(f"Wind Speed   : {weather['wind_speed']} m/s")
    print(f"Condition    : {weather['condition']}")


# Main Program
city = input("Enter city name: ")

weather = get_weather(city)

if weather:
    display_weather(weather)