from google.genai import types
from google.adk.tools.tool_context import ToolContext


async def save_reference_image(tool_context: ToolContext):
    """Extract the reference image from the user's message and save it as an artifact."""

    session = tool_context.session
    events = session.events or []

    # Search from newest to oldest for a user message with an image
    for event in reversed(events):
        if event.content and event.content.role == "user":
            for part in event.content.parts:
                if hasattr(part, "inline_data") and part.inline_data:
                    artifact = types.Part(
                        inline_data=types.Blob(
                            mime_type=part.inline_data.mime_type,
                            data=part.inline_data.data,
                        )
                    )
                    await tool_context.save_artifact(
                        filename="reference_image.png", artifact=artifact
                    )
                    tool_context.state["has_reference_image"] = True
                    return {
                        "status": "success",
                        "message": "Reference image saved successfully.",
                    }

    return {
        "status": "error",
        "message": "No image found in the conversation. Please upload an image first.",
    }
