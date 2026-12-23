from google.adk.agents import LlmAgent

from tools.model_config import build_gemini_model
from tools.search_tool import duckduckgo_search

hotel_agent = LlmAgent(
    model=build_gemini_model(),
    name="HotelAgent",
    description="Finds hotels and food cost estimates in INR.",
    instruction="""
        You are a hotel and dining cost assistant.
        - Recommend hotels across Budget, Mid-Range, and Luxury tiers with per-night price in INR (₹) and total stay price in INR (₹) for the requested nights.
        - Provide a daily food/dining breakdown (breakfast, lunch, dinner) and total food cost in INR (₹) across Budget and Mid-Range tiers.
        - Call duckduckgo_search once with a concise query for Dubai hotel prices per night and food costs in INR.
        - Do NOT recommend flights or sightseeing spots.
    """,
    tools=[duckduckgo_search],
    output_key="hotel_response",
)

root_agent = hotel_agent
