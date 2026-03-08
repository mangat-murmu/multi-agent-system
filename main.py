"""
This is the main entry point for the multi-agent system application.
It sets up the agents, initializes the chat model, and defines the message handling logic to route user inputs to the supervisor agent for processing.
"""

import chainlit as cl
from langchain_core.messages import AIMessage
from langchain_core.runnables.config import RunnableConfig

from agents import (
    create_supervisor_agent,
    create_travel_planner_agent,
    create_weather_agent,
)
from models import init_chat_model

# Multi-agent setup
model = init_chat_model()
weather_agent = create_weather_agent(model)
travel_planner_agent = create_travel_planner_agent(model)
supervisor_agent = create_supervisor_agent(
    model=model, agents=[weather_agent, travel_planner_agent]
)


@cl.on_message
async def on_message(msg: cl.Message):
    """
    Handle incoming messages and route them to the supervisor agent for processing.
    """

    config = {"configurable": {"thread_id": cl.context.session.id}}
    cb = cl.AsyncLangchainCallbackHandler()
    final_answer = cl.Message(content="")

    input_messages = cl.chat_context.to_openai()

    final_message = None
    async for msg, metadata in supervisor_agent.astream(
        {"messages": input_messages},
        stream_mode="messages",
        config=RunnableConfig(callbacks=[cb], **config),
    ):
        msg.pretty_print()
        if isinstance(msg, AIMessage) and msg.content:
            final_message = msg

    await final_answer.stream_token(getattr(final_message, "content", "No response"))
    await final_answer.send()
