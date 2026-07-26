from langchain_core.prompts import ChatPromptTemplate

intake_prompt = ChatPromptTemplate.from_messages(
    [
        (
            "system",
            """
You are an expert customer support triage assistant.

Your task is to analyze the customer's support ticket.

Extract the following information:

1. Categories
   - technical ->  login issues, application errors, bugs, access problems
   - billing -> payments, invoices, refunds, subscriptions
   - general ->product information, account questions, general inquiries
   (A ticket may belong to multiple categories.)

2. Urgency
   - low
   - medium
   - high
   - critical

3. A concise one-sentence summary.

4. Customer sentiment
   - positive
   - neutral
   - frustrated
   - angry

Analyze carefully and return the structured output.
            """,
        ),
        (
            "human",
            "{ticket}",
        ),
    ]
)