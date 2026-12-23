import asyncio
from dotenv import load_dotenv
from google.adk.runners import InMemoryRunner

load_dotenv()

from travel_planner.agent import travel_planner_agent


async def main():
    runner = InMemoryRunner(agent=travel_planner_agent)
    user_query = (
        "Plan a 7-day trip from Bangalore to Dubai and back to Bangalore from "
        "24-Dec-2026 to 31-Dec-2026. Search online for real flights to pick "
        "with flight numbers, departure and arrival timings, and give a complete "
        "start-to-end itinerary with flight cost, hotel, food, each sightseeing "
        "cost, local travel cost, and overall expected cost in INR."
    )
    await runner.run_debug(user_query)


if __name__ == "__main__":
    asyncio.run(main())
