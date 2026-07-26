
from state import SupportState
from langgraph.types import Send


def router(state: SupportState):
    return [
        Send(category, state)
        for category in state["categories"]
    ]
