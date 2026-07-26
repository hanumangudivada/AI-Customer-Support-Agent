from config import llm
from state import SupportState

from models.agent_response import AgentResponse
from prompts.technical_prompt import technical_prompt
from scripts.retriever import technical_retriever


structured_llm = llm.with_structured_output(AgentResponse)

chain = technical_prompt | structured_llm


def technical_node(state: SupportState):
    
    query = f"Ticket: {state['ticket']}\nSummary: {state['summary']}"
    
     # Retrieve relevant documents
    docs = technical_retriever.invoke(query)
    
    
    context = "\n\n".join(
        doc.page_content for doc in docs
    )
    
    if not context:
        context = "No relevant billing information found."

    result = chain.invoke(
        {
            "ticket": state["ticket"],
            "summary": state["summary"],
            "categories": state["categories"],
            "urgency": state["urgency"],
            "sentiment": state["sentiment"],
            "context": context
        }
    )

    responses = state.get("responses", {})

    responses["technical"] = {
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