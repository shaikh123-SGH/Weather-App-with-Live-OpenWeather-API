
import os
import requests
from dotenv import load_dotenv
from datetime import datetime
from collections import defaultdict

# Load API key from .env file
load_dotenv()

API_KEY = os.getenv("OPENWEATHER_KEY")

CURRENT_URL = "https://api.openweathermap.org/data/2.5/weather"
FORECAST_URL = "https://api.openweathermap.org/data/2.5/forecast"

# Store results briefly to reduce API requests
weather_cache = {}
CACHE_DURATION = 600


def get_api_data(url, city):
    """Fetch weather information from OpenWeather API."""

    if not API_KEY:
        print("API key missing. Please check your .env file.")
        return None

    cache_key = (url, city.lower())
    current_time = datetime.now().timestamp()

    if cache_key in weather_cache:
        saved_time, saved_data = weather_cache[cache_key]

        if current_time - saved_time < CACHE_DURATION:
            return saved_data

    params = {
        "q": city,
        "appid": API_KEY,
        "units": "metric"
    }

    try:
        response = requests.get(url, params=params, timeout=10)

        if response.status_code == 404:
            print("City not found. Please enter a valid city.")
            return None

        if response.status_code == 401:
            print("Invalid API key or key not activated yet.")
            return None

        response.raise_for_status()

        data = response.json()

        weather_cache[cache_key] = (current_time, data)

        return data

    except requests.exceptions.Timeout:
        print("Request timed out. Please try again.")

    except requests.exceptions.ConnectionError:
        print("Network problem. Check your internet connection.")

    except requests.exceptions.RequestException as error:
        print("API request failed:", error)

    except ValueError:
        print("Invalid response received from the API.")

    return None


def show_current_weather(city):
    """Display current weather details."""

    data = get_api_data(CURRENT_URL, city)

    if not data:
        return

    main = data.get("main", {})
    weather = data.get("weather", [])
    wind = data.get("wind", {})

    description = "Not available"

    if weather:
        description = weather[0].get("description", "Not available")

    print("\n" + "=" * 45)
    print("             CURRENT WEATHER")
    print("=" * 45)

    print("City        :", data.get("name", city))
    print("Temperature :", main.get("temp", "N/A"), "°C")
    print("Feels Like  :", main.get("feels_like", "N/A"), "°C")
    print("Humidity    :", main.get("humidity", "N/A"), "%")
    print("Description :", description.title())
    print("Wind Speed  :", wind.get("speed", "N/A"), "m/s")

    print("=" * 45)


def show_forecast(city):
    """Display a five-day weather forecast."""

    data = get_api_data(FORECAST_URL, city)

    if not data:
        return

    forecast_list = data.get("list", [])

    if not forecast_list:
        print("Forecast information is not available.")
        return

    daily_forecast = defaultdict(list)

    # Group forecast entries by date
    for item in forecast_list:
        date = item.get("dt_txt", "").split(" ")[0]

        if date:
            daily_forecast[date].append(item)

    print("\n" + "=" * 65)
    print("                    FIVE-DAY FORECAST")
    print("=" * 65)

    print(f"{'DATE':<15}{'TEMP':<15}{'WEATHER'}")
    print("-" * 65)

    count = 0

    for date, entries in sorted(daily_forecast.items()):

        # Select the forecast closest to 12 PM
        selected = min(
            entries,
            key=lambda item: abs(
                int(item.get("dt_txt", "00:00:00 00:00:00")[11:13]) - 12
            )
        )

        temperature = selected.get("main", {}).get("temp", "N/A")
        weather = selected.get("weather", [])

        description = "Not available"

        if weather:
            description = weather[0].get(
                "description", "Not available"
            )

        formatted_date = datetime.strptime(
            date, "%Y-%m-%d"
        ).strftime("%d %b %Y")

        print(
            f"{formatted_date:<15}"
            f"{str(temperature) + ' °C':<15}"
            f"{description.title()}"
        )

        count += 1

        if count == 5:
            break

    print("=" * 65)


def main():
    """Main application loop."""

    print("\n" + "=" * 45)
    print("       WELCOME TO WEATHER APP")
    print("=" * 45)

    if not API_KEY:
        print("Please add your API key inside the .env file.")
        return

    print("Enter a city name to check its weather.")
    print("Press Enter without typing a city to exit.")

    while True:

        city = input("\nEnter city name: ").strip()

        if not city:
            print("\nThank you for using Weather App!")
            break

        show_current_weather(city)
        show_forecast(city)


if __name__ == "__main__":
    main()
