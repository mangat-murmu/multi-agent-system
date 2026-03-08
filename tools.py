"""
This module defines the tools that can be used by the agents in the multi-agent system.
In this example, we have a simple tool to fetch weather information for a given city."""

from langchain.tools import tool


@tool
def get_weather(city: str) -> str:
    """Get weather for a city."""
    # Fetch current weather data from a public API (e.g., OpenWeatherMap)
    # This is a simplified example - replace with actual API call
    response = {
        "coord": {"lon": -74.006, "lat": 40.7143},
        "weather": [
            {"id": 803, "main": "Clouds", "description": "broken clouds", "icon": "04d"}
        ],
        "base": "stations",
        "main": {
            "temp": 52.34,
            "feels_like": 50.12,
            "temp_min": 50.00,
            "temp_max": 54.50,
            "pressure": 1015,
            "humidity": 62,
        },
        "visibility": 10000,
        "wind": {"speed": 9.22, "deg": 230},
        "clouds": {"all": 75},
        "dt": 1710000000,
        "sys": {
            "type": 2,
            "id": 2008191,
            "country": "US",
            "sunrise": 1709981234,
            "sunset": 1710023456,
        },
        "timezone": -18000,
        "id": 5128581,
        "name": city,
        "cod": 200,
    }

    return response
