from google.adk.agents import Agent

class OutlineValidationChecker(Agent):
    def __init__(self, model: str):
        super().__init__(
            name="OutlineValidationChecker",
            model=model,
            desciption="Validates that the outline is usable.",
            instruction="""
Check the outline in state `blog_outline`. If it has a title, intro,
4-6 sections, and a conclusion, respond exactly "ok".
Otherwise respond exactly "retry" and list missing pieces.
""",
            output_key="validation_result"
        )
