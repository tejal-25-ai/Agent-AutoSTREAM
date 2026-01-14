from agents.intent_classifier import classify_intent
#from agents.rag_agent import rag_answer
from agents.backup_rag_agent import rag_answer

from agents.lead_agent import handle_lead

def intent_node(state):
    state["intent"] = classify_intent(state["messages"][-1])
    return state

def rag_node(state):
    response = rag_answer(state["messages"][-1])
    state["messages"].append(response)
    return state

def lead_node(state):
    response = handle_lead(state, state["messages"][-1])
    state["messages"].append(response)
    return state



""