import asyncio
from google.adk.agents import LlmAgent
from google.adk.runners import InMemoryRunner
from google.adk.tools.preload_memory_tool import PreloadMemoryTool
from google.genai.types import Content, Part
from dotenv import load_dotenv

load_dotenv()

agent = LlmAgent(
    model="gemini-3.5-flash-lite",
    name="FlightAgent",
    description="""
        Your departure city is {departure},
        Tell me the optimal route between flights    
    """,
    tools=[PreloadMemoryTool()]
)

runner = InMemoryRunner(agent=agent, app_name="agent")

async def run_dialogue():
    session_id = "session_1"

    await runner.session_service.create_session(
        app_name=runner.app_name,
        user_id="user1",
        session_id=session_id,
    )

    print(f"User: Im travelling to Tokyo.")
    content = Content(role="user", parts=[Part(text="Im travelling to Tokyo.")])

    async for event in runner.run_async(user_id="user1", session_id=session_id, new_message=content):
        if event.content and event.content.parts and event.author != "user":
            for part in event.content.parts:
                if part.text:
                    print(f"Agent: {part.text}")

    session = await runner.session_service.get_session(
        app_name=runner.app_name,
        user_id="user1",
        session_id=session_id
    )

    await runner.memory_service.add_session_to_memory(session)

    print("\n")
    print(f"User: Where am I travelling?")
    content = Content(role="user", parts=[Part(text="Where am I travelling?")])

    async for event in runner.run_async(user_id="user1", session_id=session_id, new_message=content):
        if event.content and event.content.parts and event.author != "user":
            for part in event.content.parts:
                if part.text:
                    print(f"Agent: {part.text}")
                    
asyncio.run(run_dialogue())