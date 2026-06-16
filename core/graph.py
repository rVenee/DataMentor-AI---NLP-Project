from langgraph.graph import StateGraph, END
from core.state import DataMentorState
from core.nodes import supervisor_node, data_wrangler_node, model_architect_node, compiler_node

workflow = StateGraph(DataMentorState)

workflow.add_node("supervisor", supervisor_node)
workflow.add_node("data_wrangler", data_wrangler_node)
workflow.add_node("model_architect", model_architect_node)
workflow.add_node("compiler", compiler_node)

workflow.set_entry_point("supervisor")

def router_logic(state: DataMentorState):
    return state["route_decision"]

workflow.add_conditional_edges(
    "supervisor",
    router_logic,
    {
        "data_wrangler": "data_wrangler",
        "model_architect": "model_architect",
        "both": "data_wrangler"
    }
)

def data_edge(state: DataMentorState):
    if state["route_decision"] == "both":
        return "model_architect"
    return "compiler"

workflow.add_conditional_edges(
    "data_wrangler",
    data_edge,
    {
        "model_architect": "model_architect",
        "compiler": "compiler"
    }
)

workflow.add_edge("model_architect", "compiler")
workflow.add_edge("compiler", END)

app = workflow.compile()