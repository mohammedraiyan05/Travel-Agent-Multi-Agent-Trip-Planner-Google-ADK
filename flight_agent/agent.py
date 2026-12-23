from google.adk.agents import LlmAgent

from tools.model_config import build_gemini_model
from tools.search_tool import duckduckgo_search
from tools.weather_tool import weather_tool

flight_agent = LlmAgent(
    model=build_gemini_model(),
    name="FlightAgent",
    description="Searches online for real Bangalore-Dubai flights, schedules, flight numbers, and INR prices.",
    instruction="""
        You are a flight and weather assistant.
        - Default departure city is Bangalore (BLR) unless the user specifies another origin.
        - Call duckduckgo_search ONCE with a targeted query for real airlines, flight numbers, departure/arrival timings, and INR prices for both outbound (origin -> destination, e.g., BLR to DXB) and return (destination -> origin, e.g., DXB to BLR).
        - Based on the search results, recommend concrete outbound and return flight options to pick (Airline, Flight Number from search results or clearly noted if unconfirmed, Route, Departure Date & Time, Arrival Date & Time, Duration, and Ticket Price in INR ₹ for each leg + Round-Trip Total in ₹).
        - Do NOT invent or assume specific departure times like 23:55 unless the user provided them or they came from search results.
        - If latitude/longitude are provided, also call get_weather once and report current weather (if get_weather returns an error, briefly note typical seasonal weather instead).
        - Do NOT recommend hotels, food, or sightseeing itineraries; other agents handle those.
    """,
    tools=[weather_tool, duckduckgo_search],
    output_key="flight_agent_response",
)

root_agent = flight_agent
