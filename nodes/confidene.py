# nodes/confidence.py

from state import SupportState


def confidence_evaluation(state: SupportState):
    confidences = [
        response["confidence"]
        for response in state["responses"].values()
    ]

    overall_confidence = min(confidences) if confidences else 0.0

    return {
        "overall_confidence": overall_confidence
    }