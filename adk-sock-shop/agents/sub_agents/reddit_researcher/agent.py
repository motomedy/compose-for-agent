"""Reddit Researcher Agent"""

import os
import logging

from google.adk import Agent
from google.adk.models.lite_llm import LiteLlm

from . import prompt
from ...tools import create_mcp_toolsets

tools = create_mcp_toolsets(tools_cfg=["mcp/brave:brave_web_search"])
api_base_url = os.environ.get('OLLAMA_BASE_URL', 'http://localhost:11434')
api_base_model = os.environ.get('AI_DEFAULT_MODEL', 'qwen3:1.7b')

logging.info(f"Reddit Research: Use model {api_base_model} and url {api_base_url}")

reddit_researcher_agent = Agent(
    model=LiteLlm(model=f"{api_base_model}", api_base=f"{api_base_url}"),
    name="reddit_researcher_agent",
    instruction=prompt.PROMPT,
    tools=tools,  # type: ignore
)
