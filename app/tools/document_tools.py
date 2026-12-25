from langchain_core.tools import tool
from app.output.printing_agent import print_message
from langchain.tools import tool
from pathlib import Path
from typing import Annotated
from langgraph.prebuilt import InjectedState

@tool
def update(
    content: str,
    state: Annotated[dict, InjectedState]
) -> str:
    """Update the current document content."""
    if not content:
        return "Content Not updated"

    return f"Document updated successfully:\n{content}"

@tool
def save(
    file_name: str,
    state: Annotated[dict, InjectedState]
) -> str:
    """Save the current document to a text file."""

    from pathlib import Path
    content = state["document_content"]
    if not content:
        return "No content available to save."
    output_dir = Path("output")
    output_dir.mkdir(exist_ok=True)

    if not file_name.endswith(".txt"):
        file_name += ".txt"

    path = output_dir / file_name
    path.write_text(content, encoding="utf-8")

    return f"Document saved: {path}"

ai_tools = [save, update]