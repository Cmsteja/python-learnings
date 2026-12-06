# We will be creating a sequential graph
from typing import TypedDict

from langgraph import graph
from langgraph.graph import  StateGraph
class AgentState(TypedDict):
    name: str
    age: str
    final: str

def first_node(state: AgentState)->AgentState:
    state["final"]=f'Hi {state["name"]}'
    return state

def second_node(state: AgentState)->AgentState:
    state["final"]=state["final"]+f'You are {state["name"]} years old'
    return state


if __name__ == "__main__":
    graph = StateGraph(AgentState)
    graph.add_node("first", first_node)
    graph.add_node("second", second_node)
    graph.set_entry_point("first")
    graph.add_edge("first", "second")
    graph.set_finish_point("second")

    app = graph.compile()
    print(app.get_graph().print_ascii())