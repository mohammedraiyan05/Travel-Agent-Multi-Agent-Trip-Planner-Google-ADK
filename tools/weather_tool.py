import requests
from google.adk.tools import FunctionTool


def get_weather(coords: dict) -> dict:
    """Fetch current weather for a latitude and longitude using Open-Meteo.

    Args:
        coords: Dictionary containing ``latitude`` and ``longitude`` floats.

    Returns:
        JSON weather response from Open-Meteo or an error dictionary.
    """
    lat = coords.get("latitude")
    lon = coords.get("longitude")

    if lat is None or lon is None:
        return {"error": "latitude & longitude required"}

    url = "https://api.open-meteo.com/v1/forecast"
    params = {
        "latitude": lat,
        "longitude": lon,
        "current_weather": True,
    }
    resp = requests.get(url, params=params, timeout=10)
    resp.raise_for_status()
    return resp.json()


weather_tool = FunctionTool(get_weather)
