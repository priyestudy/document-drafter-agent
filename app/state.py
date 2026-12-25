from typing import TypedDict, Dict, Annotated, Sequence
from langchain_core.messages import (
    BaseMessage
)
from langgraph.graph.message import add_messages

#status: running / success / error
class AgentState(TypedDict):
    message: Annotated[Sequence[BaseMessage], add_messages]
    document_content: str
    loop_count: int
    error: str | None
    status: str


