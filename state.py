from typing import TypedDict
from typing import Annotated, TypedDict


def merge_responses(left: dict, right: dict) -> dict:
    return {**left, **right}

class SupportState(TypedDict):
    # Original customer ticket
    ticket: str

    # Information extracted by the Intake node
    categories: list[str]
    urgency: str
    summary: str
    sentiment: str

    # Multiple agents can update this simultaneously
    context: str
    responses: Annotated[dict, merge_responses]
    

    # Final decision
    overall_confidence: float
    final_response: str
    resolution_status: str

    # Human escalation
    escalation_required: bool
    escalation_summary: str
    review_feedback: str