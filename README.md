# Project 05: Weather App with OpenWeatherMap API

Fetches current weather for a city using the OpenWeatherMap Current Weather API.

## Requirements
- Python 3.9 or newer
- Internet connection
- Your own OpenWeatherMap API key

## Windows setup
1. Install dependencies: `python -m pip install -r requirements.txt`
2. Copy `.env.example` and rename the copy to `.env`.
3. Open `.env` and replace the example value with your own API key.
4. Run: `python main.py`

## Features
- Current temperature and feels-like temperature
- Humidity, weather description and wind speed
- Handles missing/invalid API keys and unknown cities

## Important security note
Never upload `.env` or share your API key. The `.gitignore` file excludes `.env` from Git. Each learner should obtain and use their own API key.
