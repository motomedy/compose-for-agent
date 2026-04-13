import os

from google.adk.agents import Agent
from google.adk.models.lite_llm import LiteLlm

bob_agent = Agent(
    model=LiteLlm(
        model=os.environ.get("BOB_CHAT_MODEL", "qwen3:1.7b"),
        api_base=os.environ.get("BOB_BASE_URL", "http://localhost:11434"),
        temperature=0.0,
    ),
    name=os.environ.get("BOB_AGENT_NAME"),
    description=os.environ.get("BOB_AGENT_DESCRIPTION"),
    instruction=os.environ.get("BOB_AGENT_INSTRUCTION"),
)
