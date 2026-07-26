from retriever import billing_retriever

query = "I was charged twice for my subscription."

docs = billing_retriever.invoke(query)
print(f"Retrieved {len(docs)} documents")

for i, doc in enumerate(docs, 1):
    print(f"\nResult {i}")
    print(doc.page_content)