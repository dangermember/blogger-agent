# agent.py
import os
import sys
from pathlib import Path
import datetime

from dotenv import load_dotenv
from google.adk.agents import Agent, LoopAgent
from google.adk.tools import agent_tool

load_dotenv()
MODEL = os.getenv("MODEL", "gemini-flash-latest")

# sub-agent: Planner
blog_planner = Agent(
    name="BlogPlanner",
    model=MODEL,
    description="Created a practical, skimmable outline in Markdown.",
    instruction="""
You are a technical content strategist. Produce a clear Markdown outline with:
- Title
- Short intro
- 4-6 main sections (each with 2-3 bullets)
- conclusion
If `codebase_context` exists in state, wave in specific section/snippets.
Return only the outline in Markdown.
""",
    output_key="blog_outline",
)
