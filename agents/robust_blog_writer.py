from google.adk.agents import LoopAgent

from .blog_writer import blog_writer
from .blog_post_validation import BlogPostValidationChecker

robust_blog_writer = LoopAgent(
    name="RobustBlogWriter",
    description="Retries writing if validation fails.",
    sub_agents=[blog_writer, BlogPostValidationChecker()],
    max_iterations=3,
)
