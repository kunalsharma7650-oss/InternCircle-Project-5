import requests

# ==================================
# PROJECT 05 - WEATHER APP
# ==================================

# YAHAN APNI API KEY DALO
API_KEY = "b11de47490058bab647cfaed375122f8"

BASE_URL = "https://api.openweathermap.org/data/2.5/weather"


def get_weather(city):

    params = {
        "q": city,
        "appid": API_KEY,
        "units": "metric"
    }

    try:
        response = requests.get(BASE_URL, params=params, timeout=15)

        if response.status_code == 404:
            print("\nCity not found! Please enter a valid city.")
            return

        if response.status_code == 401:
            print("\nInvalid API key! Please check your API key.")
            return

        response.raise_for_status()

        data = response.json()

        # Extract weather details
        city_name = data["name"]
        country = data["sys"]["country"]
        temperature = data["main"]["temp"]
        feels_like = data["main"]["feels_like"]
        humidity = data["main"]["humidity"]
        pressure = data["main"]["pressure"]
        weather = data["weather"][0]["description"]
        wind_speed = data["wind"]["speed"]

        # Display weather report
        print("\n" + "=" * 40)
        print("          WEATHER REPORT")
        print("=" * 40)

        print(f"City         : {city_name}, {country}")
        print(f"Temperature  : {temperature} °C")
        print(f"Feels Like   : {feels_like} °C")
        print(f"Weather      : {weather.title()}")
        print(f"Humidity     : {humidity}%")
        print(f"Pressure     : {pressure} hPa")
        print(f"Wind Speed   : {wind_speed} m/s")

        print("=" * 40)

    except requests.exceptions.Timeout:
        print("\nRequest timed out. Try again.")

    except requests.exceptions.ConnectionError:
        print("\nPlease check your internet connection.")

    except requests.exceptions.RequestException as error:
        print("\nAPI Error:", error)

    except (KeyError, IndexError):
        print("\nUnable to read weather information.")


def main():

    print("\n========================================")
    print("          PYTHON WEATHER APP")
    print("========================================")

    while True:

        city = input("\nEnter city name: ").strip()

        if city == "":
            print("Please enter a city name!")
            continue

        get_weather(city)

        choice = input("\nCheck another city? (yes/no): ").lower().strip()

        if choice != "yes":
            print("\nThank you for using Weather App!")
            break


if __name__ == "__main__":
    main()