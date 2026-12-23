import asyncio
from ddgs import DDGS
from dotenv import load_dotenv
from google.adk.agents import Agent
from google.adk.runners import InMemoryRunner

load_dotenv()


def duckduckgo_search(query: str) -> dict:
    """Search the web using DuckDuckGo for up-to-date travel and flight information.

    Args:
        query: The search query string.

    Returns:
        A dictionary containing search status and matching results.
    """
    try:
        results = DDGS().text(query, max_results=5)
        return {"status": "success", "results": results}
    except Exception as exc:
        return {"status": "error", "error_message": str(exc)}


flight_agent = Agent(
    model="gemini-3.5-flash-lite",
    name="FlightAgent",
    description="Finds flight options for a destination and date.",
    instruction=(
        "You are a helpful flight search assistant. Always call the "
        "duckduckgo_search tool immediately to look up current flight prices, "
        "airlines, and options before answering—do not ask clarifying "
        "questions first when origin and destination are provided."
    ),
    tools=[duckduckgo_search],
)


async def main():
    runner = InMemoryRunner(agent=flight_agent)
    await runner.run_debug("Find me a flight from Chennai to Bangalore next month under $50.")


if __name__ == "__main__":
    asyncio.run(main())
