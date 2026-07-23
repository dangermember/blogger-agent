from google.adk.agents import LoopAgent

from agents import blog_planner, OutlineValidationChecker

robust_blog_planner = LoopAgent(
    name="RobustBlogPlanner",
    description="Retries planning if validation fails.",
    sub_agents=[blog_planner, OutlineValidationChecker()],
    max_iterations=3,
)
