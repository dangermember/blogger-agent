from google.adk.agents import LoopAgent

from agents import blog_writer, BlogPostValidationChecker

robust_blog_writer = LoopAgent(
    name="RobustBlogWriter",
    description="Retries writing if validation fails.",
    sub_agents=[blog_writer, BlogPostValidationChecker()],
    max_iterations=3,
)
