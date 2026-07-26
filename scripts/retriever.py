from langchain_huggingface import HuggingFaceEmbeddings
from langchain_chroma import Chroma

embeddings = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)

billing_db = Chroma(
    persist_directory="vectorstores/billing_db",
    embedding_function=embeddings
)
print("Billing DB Count:", billing_db._collection.count())

technical_db = Chroma(
    persist_directory="vectorstores/technical_db",
    embedding_function=embeddings
)

general_db = Chroma(
    persist_directory="vectorstores/general_db",
    embedding_function=embeddings
)

billing_retriever = billing_db.as_retriever(
    search_kwargs={"k": 3}
)

technical_retriever = technical_db.as_retriever(
    search_kwargs={"k": 3}
)

general_retriever = general_db.as_retriever(
    search_kwargs={"k": 3}
)