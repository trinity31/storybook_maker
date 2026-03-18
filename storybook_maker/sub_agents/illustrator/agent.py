from google.adk.agents import Agent
from .prompt import ILLUSTRATOR_DESCRIPTION, ILLUSTRATOR_PROMPT
from .tools import generate_images

MODEL = "gemini-3.1-flash-lite-preview"

illustrator_agent = Agent(
    name="IllustratorAgent",
    description=ILLUSTRATOR_DESCRIPTION,
    instruction=ILLUSTRATOR_PROMPT,
    model=MODEL,
    output_key="illustrator_output",
    tools=[generate_images],
)
