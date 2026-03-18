from google.adk.agents import Agent
from google.adk.tools.agent_tool import AgentTool
from .prompt import STORYBOOK_MAKER_DESCRIPTION, STORYBOOK_MAKER_PROMPT
from .sub_agents.story_writer.agent import story_writer_agent
from .sub_agents.illustrator.agent import illustrator_agent
from .tools import save_reference_image

MODEL = "gemini-3.1-flash-lite-preview"

storybook_maker_agent = Agent(
    name="StorybookMakerAgent",
    model=MODEL,
    description=STORYBOOK_MAKER_DESCRIPTION,
    instruction=STORYBOOK_MAKER_PROMPT,
    tools=[
        save_reference_image,
        AgentTool(agent=story_writer_agent),
        AgentTool(agent=illustrator_agent),
    ],
)

root_agent = storybook_maker_agent
