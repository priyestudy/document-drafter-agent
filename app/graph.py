
from langgraph.graph import StateGraph, START, END
from langgraph.prebuilt import ToolNode
from app.state import AgentState
from app.agents.document_agent import ModelAgent
from app.tools.document_tools import ai_tools
from app.output.printing_agent import launch_graph

def create_graph(model_agent: ModelAgent):

    graph = StateGraph(AgentState)

    graph.add_node("agent", model_agent.draft_document)
    graph.add_node("tools", ToolNode(tools=ai_tools,messages_key="message"))
    graph.add_node("human_feedback", model_agent.human_feedback)

    graph.add_edge(START, "agent")

    graph.add_conditional_edges(
        "agent",
        ModelAgent.should_continue,
        {
            "tools": "tools",
            "end": END,
            "feedback": "human_feedback",
        }
    )

    graph.add_conditional_edges(
        "human_feedback",
        ModelAgent.should_save_or_continue,
        {
            "save": "tools",
            "continue": "agent",
        }
    )

    graph.add_edge("tools", "agent")
    app = graph.compile()
    launch_graph(app)

    return app    
    
