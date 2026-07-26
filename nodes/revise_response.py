from config import llm
from state import SupportState
from prompts.revision_prompt import revision_prompt

chain = revision_prompt | llm


def revise_response(state: SupportState):

    result = chain.invoke(
        {
            "response": state["final_response"],
            "feedback": state["review_feedback"],
        }
    )

    return {
        "final_response": result.content,
        "resolution_status": "resolved_after_review",
    }