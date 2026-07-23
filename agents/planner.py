from google.adk.agents import Agent

from config import MODEL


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