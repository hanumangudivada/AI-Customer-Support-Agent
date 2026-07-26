import pandas as pd
from langchain_core.documents import Document

df = pd.read_csv("aa_dataset-tickets-multi-lang-5-2-50-version.csv")

print(f"Total Tickets: {len(df)}")
print(df["queue"].unique())

billing_df=df[df["queue"]=="Billing and Payments"]

technical_df = df[
    df["queue"].isin([
        "Technical Support",
        "IT Support",
        "Service Outages and Maintenance"
    ])
]

general_df = df[
    df["queue"].isin([
        "Customer Service",
        "Product Support",
        "Returns and Exchanges",
        "Sales and Pre-Sales",
        "General Inquiry"
    ])
]
print("Billing   :", len(billing_df))
print("Technical :", len(technical_df))
print("General   :", len(general_df))

def create_documents(df):
    documents = []

    for _, row in df.iterrows():

        content = f"""
Subject:
{row['subject']}

Customer Query:
{row['body']}

Support Resolution:
{row['answer']}

Priority:
{row['priority']}

Type:
{row['type']}
"""

        documents.append(
            Document(
                page_content=content,
                metadata={
                    "queue": row["queue"],
                    "language": row["language"]
                }
            )
        )

    return documents


billing_docs = create_documents(billing_df)
technical_docs = create_documents(technical_df)
general_docs = create_documents(general_df)

print(billing_docs[0])
print(len(technical_docs))
print(len(general_docs))