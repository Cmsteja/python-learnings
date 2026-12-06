
#
# Define more complex Agent State
# Create  processing node that performs operations on list data
# Setup a langgraph that porcess and outputs computed results
# Invoke the graph with structured inputs and retrieve outputs


from typing import TypedDict, Dict, List
from langgraph.graph import StateGraph
from IPython.display import Image, display



class AgentState(TypedDict):
    name: str
    values: List[int]
    result: str


def process_values(state: AgentState):
    """This function handles multiple different inputs"""
    state["result"] = f"Hi there {state['name']}! your sum = {sum(state['values'])}"
    return state

if __name__ == '__main__':
    graph = StateGraph(AgentState)
    graph.add_node("processor", process_values)
    graph.set_entry_point("processor")
    graph.set_finish_point("processor")
    app = graph.compile()
    print(app.get_graph().draw_ascii())
    result = app.invoke({"name":"Surya", "values": [1,2,3,4,5]})
    print(result)