from pydantic import BaseModel, Field

class AgentResponse(BaseModel):
    response: str = Field(
        description="Professional response that will be sent to the customer."
    )

    confidence: float = Field(
        ge=0.0,
        le=1.0,
        description="A floating-point confidence score between 0.0 and 1.0 indicating how well the retrieved documentation supports the response."
    )