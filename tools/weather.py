import requests

from tools.constants import GEOCODE_API, WEATHER_API


def get_weather(city: str) -> str:
    """
    Returns the current weather for the given city.
    """

    geo = requests.get(f"{GEOCODE_API}?name={city}&count=1").json()

    if not geo.get("results"):
        return f"Could not find {city}"

    location = geo["results"][0]

    weather = requests.get(
        f"{WEATHER_API}"
        f"?latitude={location['latitude']}"
        f"&longitude={location['longitude']}"
        "&current=temperature_2m"
    ).json()

    current = weather["current"]

    return f"{city}: {current['temperature_2m']}°C"
