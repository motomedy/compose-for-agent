import os

from google.adk.agents import Agent
from google.adk.models.lite_llm import LiteLlm

cerebras_agent = Agent(
    model=LiteLlm(
        model=os.environ.get("CEREBRAS_CHAT_MODEL", "qwen3:1.7b"),
        api_base=os.environ.get("CEREBRAS_BASE_URL", "http://localhost:11434"),
        temperature=0.0,
    ),
    name=os.environ.get("CEREBRAS_AGENT_NAME"),
    description=os.environ.get("CEREBRAS_AGENT_DESCRIPTION"),
    instruction=os.environ.get("CEREBRAS_AGENT_INSTRUCTION"),
)
