# Will be creating a conditional graph

from typing import TypedDict, Dict, List
from langgraph.graph import StateGraph, START, END
from IPython.display import Image, display


class AgentState(TypedDict):
    number1: int
    number2: int
    finalNumber: int
    operation: str

def adder(state):
    state["finalNumber"] = state["number1"]+state["number2"]
    return state

def subtract(state):
    state["finalNumber"] = state["number1"]-state["number2"]
    return state

def router(state):
    if state["operation"]=="addition":
        return "add_operator"
    elif state["operation"]=="subtract":
        return "subtract_operator"

if __name__ == "__main__":
    graph = StateGraph(AgentState)
    graph.add_node("router", lambda state: state)
    graph.add_node("add_node", adder )
    graph.add_node("subtract_node", subtract)
    graph.add_edge(START, "router")
    graph.add_conditional_edges(
        "router",
        router,
        {
            "add_operator":"add_node",
            "subtract_operator": "subtract_node"
        }
    )
    ans = graph.compile()
    print(ans.get_graph().print_ascii())

