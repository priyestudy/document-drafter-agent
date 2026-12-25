from langchain.tools import tool, InjectedState
from typing import Annotated
from langchain_openai import ChatOpenAI
from langchain_core.messages import SystemMessage, HumanMessage, ToolMessage

from app.state import AgentState
from app.output.printing_agent import print_message 
from app.tools.document_tools import ai_tools, save

SYSTEM_PROMPT = """
You are a helpful Document Drafter AI Agent.

Rules:
1. Create and modify documents based on user instructions.
2. Use the 'update' tool whenever creating or modifying document content.
3. Use the 'save' tool whenever the user requests saving.
4. Always use the latest document_content when updating or saving.
5. Always show the complete updated document after modifications.
6. Never overwrite existing content with feedback unless instructed.
"""

class ModelAgent:
    def __init__(self):
        self.model = ChatOpenAI(base_url="http://127.0.0.1:1234/v1", 
                                      api_key="lm-studio", 
                                      model="prism-ml/bonsai-27b"
                                    ).bind_tools(tools=ai_tools)

    def draft_document(self, state: AgentState) -> AgentState:
        system_prompt = SystemMessage(content=SYSTEM_PROMPT) 
        message = state["message"]
        if not message:
            user_input = input("What type of document you want to create? ")
            state["loop_count"] = 0
        else:
            user_input = input("Provide feedback or type exit to save: ")
        
        if user_input.lower() == "exit":
            print("Exit entered...")
            result = save.invoke({
                "file_name": "document.txt",
                "state": state
                })
            return {
                "message": [HumanMessage(content="exit")],
                "status": "completed"
            }       
        human_message = HumanMessage(content=user_input)
        request = ([system_prompt] + list(state["message"]) + [human_message])

        print_message(request, "model")
        try:
            response = self.model.invoke(request)
            print_message(response, "model")
            return {
                "message": [human_message, response],
                "document_content": response.content,
                "loop_count": state["loop_count"] + 1,
                "status": "running",
                "error": None
            } 
        except Exception as e:
            return {
                "error": str(e),
                "status": "error"
            }

        
    def human_feedback(self, state: AgentState) -> dict:
        print_message(state["message"], "human_feedback")
        user_input = input(
        "\n\n\nReview the document. Provide feedback or type 'exit': "
        )
        return {
            "message": [HumanMessage(content=user_input)],
            "status": "running"
        }

    @staticmethod
    def should_save_or_continue(state: AgentState) -> str:
        print_message(state["message"], "should_save_or_continue")

        last_message = state["message"][-1]

        if last_message.content.strip().lower() == "exit":
            return "save"

        return "continue"
   
    @staticmethod
    def should_continue(state: AgentState) -> str:
        if state["status"] == "error":
            return "end"

        last_message = state["message"][-1]
        print_message(state["message"], "should_continue")
        print(f"Last Meessage = {last_message.content}:: {state["message"]}")
        if isinstance(last_message, HumanMessage):
            if last_message.content.lower() == "exit":
                return "end"
        if getattr(last_message, "tool_calls", []):
            return "tools"
        
        return "feedback"