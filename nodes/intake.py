from state import SupportState
from config import llm
from models.ticket_analysis import TicketAnalysis
from prompts.intake_prompt import intake_prompt


structured_llm = llm.with_structured_output(TicketAnalysis)
chain = intake_prompt | structured_llm

def intake_node(state: SupportState) -> dict:
    
    result = chain.invoke(
        {
            "ticket": state["ticket"]
        }
    )

    return {
        "categories": result.categories,
        "urgency": result.urgency,
        "summary": result.summary,
        "sentiment": result.sentiment,
    }