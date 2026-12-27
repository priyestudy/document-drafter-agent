from app.agents.document_agent import ModelAgent
from app.graph import create_graph

def main():
    model_agent = ModelAgent()
    graph = create_graph(model_agent)
    initial_state = {
        "message": [],
        "document_content": "",
        "loop_count": 0
    }
    result = graph.invoke(initial_state)
    print(result)


if __name__ == "__main__":
    main()
