from google.adk.agents import Agent
from pydantic import BaseModel, Field
from .prompt import STORY_WRITER_DESCRIPTION, STORY_WRITER_PROMPT


class PageOutput(BaseModel):

    page_number: int = Field(description="Page number (1-5)")
    text: str = Field(description="Story text for this page")
    visual_description: str = Field(
        description="Detailed visual description for illustration"
    )


class StoryOutput(BaseModel):

    title: str = Field(description="Title of the storybook")
    theme: str = Field(description="The theme of the story")
    pages: list[PageOutput] = Field(description="List of 5 story pages")


MODEL = "gemini-3.1-flash-lite-preview"

story_writer_agent = Agent(
    name="StoryWriterAgent",
    description=STORY_WRITER_DESCRIPTION,
    instruction=STORY_WRITER_PROMPT,
    model=MODEL,
    output_schema=StoryOutput,
    output_key="story_writer_output",
)
