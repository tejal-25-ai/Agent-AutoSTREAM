from graph.graph_builder import build_graph

graph = build_graph()

state = {
    "messages": [],
    "intent": None,
    "name": None,
    "email": None,
    "platform": None
}

print("AutoStream AI Agent (type 'exit' to quit)")

while True:
    user_input = input("\nUser: ")
    if user_input.lower() == "exit":
        break

    state["messages"].append(user_input)
    state = graph.invoke(state)

    print("Agent:", state["messages"][-1])
