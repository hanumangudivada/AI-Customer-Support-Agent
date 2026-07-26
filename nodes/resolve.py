from state import SupportState
from config import llm
from prompts.resolve_prompt import resolve_prompt


def resolve(state: SupportState):

    chain = resolve_prompt | llm

    status = chain.invoke(
        {
            "ticket": state["ticket"],
            "responses": state["responses"],
            "final_response": state["final_response"],
        }
    ).content.strip().lower()

    valid_statuses = {
        "resolved",
        "pending_customer",
        "requires_action",
        "escalated",
    }

    if status not in valid_statuses:
        status = "requires_action"

    return {
        "resolution_status": status
    }