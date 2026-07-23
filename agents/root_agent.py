# Expose planner/writer as tools so the root agent can call them explicitly
import datetime

from google.adk import Agent
from google.adk.tools import agent_tool
from .robust_blog_planner import robust_blog_planner
from .robust_blog_writer import robust_blog_writer

from config import MODEL


planner_tool = agent_tool.AgentTool(agent=robust_blog_planner)
writer_tool = agent_tool.AgentTool(agent=robust_blog_writer)

# ── Root Agent: Plan → Write ────────────────────────────────────────────────
root_agent = Agent(
    name="Blogger",
    model=MODEL,
    description="Minimal multi-agent blogger that plans and writes.",
    instruction=f"""
If the user gives a topic:
1) Call the planner tool to generate the outline.
2) Call the writer tool to produce the full draft.
3) End with 3 alternate titles and 2 tweet-length hooks.

Date: {datetime.datetime.now().strftime("%Y-%m-%d")}
""",
    tools=[
        planner_tool,  # calls RobustBlogPlanner
        writer_tool,  # calls RobustBlogWriter
    ],
)
