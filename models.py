"""
This module defines the initialization of the chat model used by the agents in the multi-agent system.
It loads environment variables and sets up the ChatOpenAI model based on the specified configuration.
"""

import os

from dotenv import load_dotenv
from langchain_openai import ChatOpenAI

load_dotenv()


def init_chat_model():
    """Initialize the ChatOpenAI model with configuration from environment variables."""

    if not os.getenv("OPENAI_MODEL_NAME"):
        raise ValueError("OPENAI_MODEL_NAME is not set in the environment variables.")

    if not os.getenv("OPENAI_API_KEY"):
        raise ValueError("OPENAI_API_KEY is not set in the environment variables.")

    model = ChatOpenAI(model=os.getenv("OPENAI_MODEL_NAME"))
    return model
