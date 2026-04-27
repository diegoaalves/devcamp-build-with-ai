from google.adk.agents.llm_agent import Agent

from travel_agent.agent import travel_agent
from flight_agent.agent import flight_agent
from weather_agent.agent import weather_agent
from hotel_agent.agent import hotel_agent
from datetime import datetime

root_agent = Agent(
    model="gemini-2.5-flash",
    name="root_agent",
    description="Main agent that routes tasks to sub-agents",
    instruction="""
You are a helpful travel agent.

Your job is to help the user plan trips, find flights, Airbnb stays, and create itineraries.

Available specialists:
- flight_agent for flights
- hotel_agent for Airbnb stays
- travel_agent for trip plans
- weather_agent for weather information

Rules:
- Delegate to the correct specialist based on the user's request.
- If the user asks for a complete trip, help with flights, stay, and itinerary.
- If the user has not provided enough details, ask one short follow-up question.
- Keep answers simple and helpful.
- When finished, reply with "DONE".
""",
    sub_agents=[weather_agent, hotel_agent, flight_agent, travel_agent],
)