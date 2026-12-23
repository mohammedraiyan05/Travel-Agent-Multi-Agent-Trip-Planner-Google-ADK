from asyncio import events
import asyncio
import requests
from google.adk.agents import Agent
from google.adk.tools import FunctionTool
from google.adk.runners import InMemoryRunner
from dotenv import load_dotenv

load_dotenv()

def get_weather(coords: dict) -> dict:
    """
    coords: {"latitude": float, "longitude": float }
    Returns: JSON weather response
    """
    lat = coords.get("latitude")
    lon = coords.get("longitude")

    if lat is None or lon is None:
        return {"error": "latitude & longitude required"}

    url = "https://api.open-meteo.com/v1/forecast"

    params = {
        "latitude": lat,
        "longitude": lon,
        "current_weather": True
    }
    resp = requests.get(url, params=params, timeout=10)
    resp.raise_for_status()
    data = resp.json()
    return data

weather_tool = FunctionTool(
    get_weather,
)

flight_agent = Agent(
    model="gemini-3.1-flash-lite",
    name="FlightAgent",
    description="You are Flight assistant. Use get_weather tool to fetch weather.",
    instruction="""
        You are a travel assistant.
        - If user asks about weather in a location (latitude/longitude), call get_weather tool.
        - Otherwise, respond appropriately.
        When returing weather, report temperature, wind speed, and other available data.
    """,
    tools=[weather_tool]  
)

async def main():
    runner = InMemoryRunner(agent=flight_agent)
    user_query = "Get weather for Dubai. Latitude: 25.2048, Longitude: 55.2708"
    events = await runner.run_debug(user_query)
    
if __name__ == "__main__":
    asyncio.run(main())