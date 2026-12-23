from google.adk.agents import ParallelAgent, SequentialAgent

from flight_agent.agent import flight_agent
from hotel_agent.agent import hotel_agent
from itinerary_planner_agent.agent import itinerary_planner_agent
from sightseeing_agent.agent import sightseeing_agent

parallel_agent = ParallelAgent(
    sub_agents=[flight_agent, sightseeing_agent, hotel_agent],
    name="TravelAgent",
    description="Fetch Bangalore-Dubai flights, sightseeing/travel costs, and hotel/food costs in parallel",
)

travel_planner_agent = SequentialAgent(
    name="TripPlannerAgent",
    sub_agents=[parallel_agent, itinerary_planner_agent],
    description="Plan a complete trip from departure flight to return landing with itemized INR costs.",
)

root_agent = travel_planner_agent
