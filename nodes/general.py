from config import llm
from state import SupportState

from models.agent_response import AgentResponse
from prompts.general_prompt import general_prompt
from scripts.retriever import general_retriever

structured_llm = llm.with_structured_output(AgentResponse)

chain = general_prompt | structured_llm


def general_node(state: SupportState):

    query = f"Ticket: {state['ticket']}\nSummary: {state['summary']}"

    # Retrieve relevant documents
    docs = general_retriever.invoke(query)

    context = "\n\n".join(
        doc.page_content for doc in docs
    )

    if not context:
        context = "No relevant general information found."

    result = chain.invoke(
        {
            "ticket": state["ticket"],
            "summary": state["summary"],
            "categories": state["categories"],
            "urgency": state["urgency"],
            "sentiment": state["sentiment"],
            "context": context,
        }
    )

    responses = state.get("responses", {})

    responses["general"] = {
    "response": result.response,
    "confidence": result.confidence,
    "retrieved_docs": [
        {
            "page_content": doc.page_content,
            "metadata": doc.metadata
        }
        for doc in docs
    ]
}

    return {
        "responses": responses
    }