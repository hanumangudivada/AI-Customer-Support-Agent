from config import llm
from state import SupportState
from prompts.aggregator_prompt import aggregator_prompt

chain = aggregator_prompt | llm


def aggregator_node(state: SupportState):

    responses = []

    for agent, data in state["responses"].items():

        responses.append(
            f"""
Agent: {agent.title()}

Confidence: {data['confidence']}

Response:
{data['response']}
"""
        )

    combined_responses = "\n\n".join(responses)

    result = chain.invoke(
        {
            "responses": combined_responses,
            "ticket": state["ticket"]
        }
    )

    return {
        "final_response": result.content
    }