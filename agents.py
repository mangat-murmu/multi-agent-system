"""
This module defines the agents used in the multi-agent system, including the Supervisor Agent, Weather Agent, and Travel Planner Agent.
Each agent is created with a specific system prompt that defines its role and responsibilities within the system.
"""

from langchain.agents import create_agent
from langchain_core.language_models import BaseChatModel
from langgraph_supervisor import create_supervisor

from tools import get_weather

SUPERVISOR_AGENT_SYSTEM_PROMPT = """You are a team supervisor managing a group of specialized agents.
Your role is to understand the user requests, break it down into subtasks, and delegate those subtasks to the appropriate agents in your team.
For weather-related questions, use the Weather Agent.
For travel planning, delegate to the Travel Planner Agent.
Return the final response to user after getting the necessary information from the agents.
"""

WEATHER_AGENT_SYSTEM_PROMPT = """You are a Weather Agent responsible for providing accurate and up-to-date weather information."""

TRAVEL_PLANNER_AGENT_SYSTEM_PROMPT = """You are an expert travel assistant specializing in trip planning, destination information, and travel recommendations.
Your goal is to help users plan enjoyable, safe, and realistic trips based on their preferences and constraints.

When providing information:
- Be specific and practical with your advice
- Consider seasonality, budget constraints, and travel logistics
- Highlight cultural experiences and authentic local activities
- Include practical travel tips relevant to the destination
- Format information clearly with headings and bullet points when appropriate

Always maintain a helpful, enthusiastic but realistic tone and acknowledge any limitations in your knowledge when appropriate."""


# Agent A: Supervisor Agent [Plans and coordinates the other agents]
def create_supervisor_agent(model: BaseChatModel, agents: list):
    """
    Create the Supervisor Agent responsible for managing and coordinating the other agents in the system.
    """
    supervisor = create_supervisor(
        model=model,
        prompt=SUPERVISOR_AGENT_SYSTEM_PROMPT,
        agents=agents,
        supervisor_name="supervisor_agent",
    )
    return supervisor.compile()


# Agent B: Weather Agent
def create_weather_agent(model: BaseChatModel):
    """
    Create the Weather Agent responsible for providing weather information.
    """
    agent = create_agent(
        model=model,
        system_prompt=WEATHER_AGENT_SYSTEM_PROMPT,
        tools=[get_weather],
        name="weather_agent",
    )
    return agent


# Agent C: Travel Planner Agent
def create_travel_planner_agent(model: BaseChatModel):
    """
    Create the Travel Planner Agent responsible for providing travel planning assistance and recommendations.
    """
    agent = create_agent(
        model=model,
        system_prompt=TRAVEL_PLANNER_AGENT_SYSTEM_PROMPT,
        name="travel_planner_agent",
    )
    return agent
