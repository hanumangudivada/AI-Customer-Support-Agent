from langgraph.graph import StateGraph, START, END

from nodes.revise_response import revise_response

from state import SupportState
from nodes.intake import intake_node
from nodes.billing import billing_node
from nodes.general import general_node
from nodes.technical import technical_node
from nodes.aggregator import aggregator_node
from nodes.confidene import confidence_evaluation
from nodes.resolve import resolve
from nodes.human_review import human_review
from nodes.decision import decision
from router import router
from langgraph.checkpoint.memory import InMemorySaver

# Create the graph builder
builder = StateGraph(SupportState)

# Register nodes
builder.add_node("intake", intake_node)
builder.add_node("billing",billing_node)
builder.add_node("general",general_node)
builder.add_node("technical",technical_node)
builder.add_node("aggregator", aggregator_node)
builder.add_node("confidence", confidence_evaluation)
builder.add_node("resolve", resolve)
builder.add_node("human_review", human_review)
builder.add_node("revise_response", revise_response)

# Define the flow
builder.add_edge(START, "intake")
builder.add_conditional_edges("intake",router)
builder.add_edge("billing", "aggregator")
builder.add_edge("technical", "aggregator")
builder.add_edge("general", "aggregator")
builder.add_edge("aggregator", "confidence")

builder.add_conditional_edges(
    "confidence",
    decision,
    {
        "resolve": "resolve",
        "human_review": "human_review"
    }
)
builder.add_edge("resolve", END)
builder.add_edge("human_review", "revise_response")
builder.add_edge("revise_response", END)

checkpointer = InMemorySaver()



# Compile the graph
graph = builder.compile(
    checkpointer=checkpointer,
    interrupt_before=["human_review"]
)


