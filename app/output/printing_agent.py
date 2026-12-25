from langchain_core.messages import HumanMessage, ToolMessage, BaseMessage,SystemMessage

def print_message(messages, call:str):
    print(f"\n\n {call} Execution starts here\n\n")
    if not messages:
        return
    for message in messages:
        if isinstance(message, ToolMessage):
            print("\n🤖 AI Tool Calls:")
            print(f"\nTool Name: {message.name}")
            print(f"\nTool Call ID: {message.tool_call_id}")
            print(f"\nTool Output: {message.content}")
        elif isinstance(message, HumanMessage):
            print(f"\n👤 User: {message.content}")
        else:
            print(f"\n Generic: {message}\n")
    print(f"\n\n {call} Execution ends here\n\n")



from pathlib import Path
from langgraph.graph import StateGraph
import subprocess
def launch_graph(app):
    # Generate PNG bytes
    png_bytes = app.get_graph().draw_mermaid_png()
    # Save PNG to Desktop
    image_path = Path.home() / "Desktop" / "langgraph_workflow.png"

    image_path.write_bytes(png_bytes)

    # Open image in macOS Preview
    subprocess.run(["open", str(image_path)])

    print(f"Graph generated: {image_path}")

        