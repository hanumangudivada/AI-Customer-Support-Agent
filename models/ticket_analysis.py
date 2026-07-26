from typing import Literal
from pydantic import BaseModel, Field

class TicketAnalysis(BaseModel):
    categories: list[Literal["billing", "technical", "general"]] = Field(
        description="List of issue categories detected in the customer ticket."
    )
    urgency: Literal["low", "medium", "high", "critical"] = Field(
        description="Urgency level of the ticket."
    )
    summary: str = Field(
        description="One-sentence summary of the customer issue."
    )
    sentiment: Literal[
        "positive",
        "neutral",
        "frustrated",
        "angry"
    ] = Field(
        description="Overall customer sentiment."
    )
     

