
from config import llm
from state import SupportState

from prompts.billing_prompt import billing_prompt
from models.agent_response import AgentResponse

from scripts.retriever import billing_retriever

print(">>> BILLING NODE STARTED <<<", flush=True)


structured_llm = llm.with_structured_output(AgentResponse)

chain = billing_prompt | structured_llm


def billing_node(state: SupportState):
    
    query = f"Ticket: {state['ticket']}\nSummary: {state['summary']}"
    
    
   
                  
    # Retrieve relevant documents
    docs = billing_retriever.invoke(query)
    
    
    context = "\n\n".join(
        doc.page_content for doc in docs
    )
    
    print("Retrieved Docs:", len(docs))
    

    for i, doc in enumerate(docs):
        print(f"\n----- Doc {i+1} -----")
        print(doc.page_content[:500])
        print(doc.metadata)
    
    if not context:
        context = "No relevant billing information found."

    # Generate response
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

    responses["billing"] = {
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
    print("========== BILLING ==========")
    print(result)
    print("Response:", result.response)
    print("Confidence:", result.confidence)
    print(type(result.confidence))
    

    return {
        "responses": responses
    }
    
   
    
    
    