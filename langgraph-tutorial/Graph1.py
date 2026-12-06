# This is a test graph to understand how to code in lang-graph
# Hello World Graph
# Objectives:
#
# 1. Understand and define the agentState structure
# 2. Create simple node functions to process and update state_classes
# 3. Set up a basic Langgraph structure
# 4. Compile and invoke a langraph
# 5. Under stand how data flows through a single node in Langgraph


from typing import Dict, TypedDict
from unittest import result

from langgraph import graph
from langgraph.graph import StateGraph

# AgentState
class AgentState(TypedDict):
    message: str

# Node
def greeting_node(state: AgentState)->AgentState:
    """Simple greeting node to the state"""
    state["message"]="Hey "+state["message"]+", how are you doing?"
    # print(state.get("message"))
    return state

if __name__ == "__main__":
    graph = StateGraph(AgentState)
    graph.add_node("greeter", greeting_node)
    graph.set_entry_point("greeter")
    graph.set_finish_point("greeter")
    app  = graph.compile()

    result = app.invoke({"message":"Surya"})
    print(result)

