
# Weather App with Live OpenWeather API

## About the Project

This is a Python-based Weather Application that fetches real-time weather information using the OpenWeather API.

Users can enter a city name and view its current weather conditions along with a five-day forecast.

## Features

- Real-time weather information
- Temperature in Celsius
- Feels-like temperature
- Humidity percentage
- Weather description
- Wind speed
- Five-day weather forecast
- API error handling
- Invalid city detection
- Secure API key using environment variables
- Short-term weather data caching

## Technologies Used

- Python
- Requests
- OpenWeather API
- JSON
- Python-dotenv

## Project Structure

```text
Weather App/
│
├── main.py
├── .env
├── .gitignore
├── requirements.txt
└── README.md
```

## Installation

1. Clone or download this repository.
2. Install the required libraries:

```bash
pip install -r requirements.txt
```

3. Create a `.env` file in the project folder.
4. Add your OpenWeather API key:

```env
OPENWEATHER_KEY=your_api_key_here
```

5. Run the application:

```bash
python main.py
```

## API Used

OpenWeather Current Weather API and 5-Day Forecast API.

https://openweathermap.org/api

## Security

The API key is stored in a `.env` file and is not included in the GitHub repository. The `.gitignore` file prevents the environment file from being tracked.

## Error Handling

The application handles:

- Invalid city names
- Invalid or inactive API keys
- Network connection problems
- Request timeouts
- API request errors

## Author

Mohammed Gaus Shaikh
