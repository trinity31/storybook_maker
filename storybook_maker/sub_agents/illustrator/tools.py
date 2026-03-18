import os
import base64

from google.genai import Client
from google.genai import types
from google.genai.types import Content, Part
from google.adk.tools.tool_context import ToolContext

client = Client(api_key=os.getenv("GOOGLE_API_KEY"))


async def _load_reference_image(tool_context: ToolContext):
    """Load reference image artifact if it exists."""
    try:
        artifact = await tool_context.load_artifact(filename="reference_image.png")
        if artifact and artifact.inline_data:
            return artifact.inline_data
    except Exception:
        pass
    return None


async def generate_images(tool_context: ToolContext):
    """Read story data from state and generate an illustration for each page."""

    story_data = tool_context.state.get("story_writer_output")
    pages = story_data.get("pages")

    # Load reference image if user uploaded one
    reference_image = None
    if tool_context.state.get("has_reference_image"):
        reference_image = await _load_reference_image(tool_context)

    existing_artifacts = await tool_context.list_artifacts()
    generated_images = []

    for page in pages:
        page_number = page.get("page_number")
        visual_description = page.get("visual_description")
        filename = f"page_{page_number}_illustration.png"

        if filename in existing_artifacts:
            generated_images.append(
                {"page_number": page_number, "filename": filename}
            )
            continue

        # Build contents with or without reference image
        if reference_image:
            contents = Content(
                parts=[
                    Part(text=f"Generate an illustration in the same art style and with the same characters as the reference image. Scene description: {visual_description}"),
                    Part(inline_data=reference_image),
                ]
            )
        else:
            contents = visual_description

        response = client.models.generate_content(
            model="gemini-3.1-flash-image-preview",
            contents=contents,
        )

        for part in response.candidates[0].content.parts:
            if hasattr(part, "inline_data") and part.inline_data:
                image_bytes = (
                    part.inline_data.data
                    if isinstance(part.inline_data.data, bytes)
                    else base64.b64decode(part.inline_data.data)
                )

                artifact = types.Part(
                    inline_data=types.Blob(
                        mime_type="image/png",
                        data=image_bytes,
                    )
                )
                await tool_context.save_artifact(
                    filename=filename, artifact=artifact
                )
                break

        generated_images.append(
            {"page_number": page_number, "filename": filename}
        )

    return {
        "status": "complete",
        "total_images": len(generated_images),
        "generated_images": generated_images,
    }
