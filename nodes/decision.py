from state import SupportState

HUMAN_REVIEW_SENTIMENTS = {
    "angry",
    "furious",
    "hostile"
}


def decision(state: SupportState):

    confidence = state["overall_confidence"]
    sentiment = state["sentiment"].lower()
    categories = state["categories"]

    # Low confidence
    if confidence < 0.75:
        return "human_review"

    # Highly emotional customers
    if sentiment in HUMAN_REVIEW_SENTIMENTS:
        return "human_review"

    # Multiple specialists involved
    if len(categories) > 1:
        return "human_review"

    return "resolve"