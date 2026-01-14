from langgraph.graph import StateGraph
from graph.states import AgentState
from graph.nodes import intent_node, rag_node, lead_node

def build_graph():
    graph = StateGraph(AgentState)

    graph.add_node("intent", intent_node)
    graph.add_node("rag", rag_node)
    graph.add_node("lead", lead_node)

    graph.set_entry_point("intent")

    graph.add_conditional_edges(
        "intent",
        lambda state: state["intent"],
        {
            1: "rag",
            2: "rag",
            3: "lead"
        }
    )

    graph.add_edge("rag", "__end__")
    graph.add_edge("lead", "__end__")

    return graph.compile()
