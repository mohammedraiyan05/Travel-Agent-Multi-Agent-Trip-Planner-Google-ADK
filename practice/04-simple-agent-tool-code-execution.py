from asyncio import Runner, events
import asyncio
from google.adk.agents import Agent
from google.adk.runners import InMemoryRunner
from google.adk.code_executors import BuiltInCodeExecutor
from dotenv import load_dotenv

load_dotenv()

flight_agent = Agent(
    model="gemini-3.1-flash-lite",
    name="FlightAgent",
    description="Finds flight options for a destination and date",
    instruction="""
        You are a flight-helper agent.
        If the user wants you to perform computation (e.g., calculate flight durations, time difference, price conversions, etc.),
        generate Python code inside ```python... ``` blocks.
        The code will be executed automatically and results returned.
    """,
    code_executor=BuiltInCodeExecutor()    
)

async def main():
    runner = InMemoryRunner(agent=flight_agent)
    user_query = "Calculate how muny hours between 2025-12-15 10:00 UTC and 2025-12-16 02:00 UTC (flight duration test)."
    events = await runner.run_debug(user_query)

if __name__ == "__main__":
    asyncio.run(main())