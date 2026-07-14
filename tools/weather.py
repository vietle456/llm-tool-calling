import requests
from utils.config import WEATHER_API, GEOCODING_API

# WMO Weather interpretation codes → human-readable description
WMO_CODES = {
    0: "Clear sky",
    1: "Mainly clear",
    2: "Partly cloudy",
    3: "Overcast",
    45: "Fog",
    48: "Depositing rime fog",
    51: "Light drizzle",
    53: "Moderate drizzle",
    55: "Dense drizzle",
    61: "Slight rain",
    63: "Moderate rain",
    65: "Heavy rain",
    66: "Light freezing rain",
    67: "Heavy freezing rain",
    71: "Slight snow",
    73: "Moderate snow",
    75: "Heavy snow",
    77: "Snow grains",
    80: "Slight rain showers",
    81: "Moderate rain showers",
    82: "Violent rain showers",
    85: "Slight snow showers",
    86: "Heavy snow showers",
    95: "Thunderstorm",
    96: "Thunderstorm with slight hail",
    99: "Thunderstorm with heavy hail",
}


def _geocode(city: str) -> dict:
    """Resolve a city name to latitude, longitude, and timezone."""
    response = requests.get(
        GEOCODING_API,
        params={"name": city, "count": 1, "language": "en", "format": "json"},
        timeout=20,
    )
    response.raise_for_status()
    data = response.json()

    results = data.get("results")
    if not results:
        raise ValueError(f"Location '{city}' not found.")

    location = results[0]
    return {
        "latitude": location["latitude"],
        "longitude": location["longitude"],
        "timezone": location.get("timezone", "auto"),
        "name": location["name"],
        "country": location.get("country", ""),
    }


def get_current_weather(city: str) -> dict:
    """
    Get the current weather for a city using Open-Meteo.

    Args:
        city: Name of the city (e.g. "Hanoi", "London", "New York").

    Returns:
        A dict with current weather data including temperature, humidity,
        wind speed, and a human-readable condition description.
    """
    location = _geocode(city)

    response = requests.get(
        WEATHER_API,
        params={
            "latitude": location["latitude"],
            "longitude": location["longitude"],
            "timezone": location["timezone"],
            "current": [
                "temperature_2m",
                "relative_humidity_2m",
                "apparent_temperature",
                "weather_code",
                "wind_speed_10m",
                "wind_direction_10m",
                "precipitation",
                "is_day",
            ],
        },
        timeout=20,
    )
    response.raise_for_status()
    data = response.json()

    current = data["current"]
    units = data["current_units"]
    weather_code = current.get("weather_code", 0)

    return {
        "location": f"{location['name']}, {location['country']}",
        "latitude": location["latitude"],
        "longitude": location["longitude"],
        "time": current.get("time"),
        "condition": WMO_CODES.get(weather_code, "Unknown"),
        "temperature": f"{current.get('temperature_2m')}{units.get('temperature_2m', '°C')}",
        "feels_like": f"{current.get('apparent_temperature')}{units.get('apparent_temperature', '°C')}",
        "humidity": f"{current.get('relative_humidity_2m')}{units.get('relative_humidity_2m', '%')}",
        "wind_speed": f"{current.get('wind_speed_10m')}{units.get('wind_speed_10m', 'km/h')}",
        "wind_direction": f"{current.get('wind_direction_10m')}{units.get('wind_direction_10m', '°')}",
        "precipitation": f"{current.get('precipitation')}{units.get('precipitation', 'mm')}",
        "is_day": bool(current.get("is_day", 1)),
    }
