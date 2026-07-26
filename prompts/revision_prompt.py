from langchain_core.prompts import ChatPromptTemplate

revision_prompt = ChatPromptTemplate.from_messages(
    [
        (
            "system",
            """
You are an expert customer support editor.

You are given:
- The original customer support response.
- Feedback from a human reviewer.

Revise the response according to the feedback.

Rules:
- Keep the response professional.
- Preserve all correct information.
- Incorporate every valid reviewer suggestion.
- Return only the revised customer response.
            """,
        ),
        (
            "human",
            """
Original Response:
{response}

Reviewer Feedback:
{feedback}
            """,
        ),
    ]
)