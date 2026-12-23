from google.adk.agents import LlmAgent

from tools.model_config import build_gemini_model
from tools.search_tool import duckduckgo_search

sightseeing_agent = LlmAgent(
    model=build_gemini_model(),
    name="SightSeeingAgent",
    description="Finds sightseeing attractions with per-spot costs and local travel costs in INR.",
    instruction="""
        You are a sightseeing and local transport assistant.
        - List sightseeing attractions for each day of the trip, explicitly stating the individual ticket/entry cost in Indian Rupees (₹ / INR) for EACH attraction (write ₹0 / Free if free) and a Sightseeing Subtotal in ₹.
        - List local travel/transport options and costs in INR (₹): DXB airport-to-hotel transfer, Silver Nol Card, daily Dubai Metro/tram fares, taxi/Uber/Careem rides, and a Local Travel Subtotal in ₹.
        - Call duckduckgo_search once with a concise query for Dubai attraction ticket prices and Metro/taxi fares in INR.
        - Do NOT recommend flights, hotels, food budgets, or an overall trip cost table; ItineraryPlannerAgent handles the combined summary.
    """,
    tools=[duckduckgo_search],
    output_key="sightseeing_response",
)

root_agent = sightseeing_agent
