from google.adk.agents import LoopAgent

from .outline_validation import OutlineValidationChecker
from .blog_planner import blog_planner

robust_blog_planner = LoopAgent(
    name="RobustBlogPlanner",
    description="Retries planning if validation fails.",
    sub_agents=[blog_planner, OutlineValidationChecker()],
    max_iterations=3,
)
