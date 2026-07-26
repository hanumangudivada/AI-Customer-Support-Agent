from langchain_text_splitters import RecursiveCharacterTextSplitter
from ingest_data import billing_docs, technical_docs, general_docs
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_chroma import Chroma

splitter = RecursiveCharacterTextSplitter(
    chunk_size=500,
    chunk_overlap=100
)

billing_chunks = splitter.split_documents(billing_docs)
technical_chunks = splitter.split_documents(technical_docs)
general_chunks = splitter.split_documents(general_docs)

embeddings = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)

Chroma.from_documents(
    billing_chunks,
    embeddings,
    persist_directory="vectorstores/billing_db"
)

Chroma.from_documents(
    technical_chunks,
    embeddings,
    persist_directory="vectorstores/technical_db"
)

Chroma.from_documents(
    general_chunks,
    embeddings,
    persist_directory="vectorstores/general_db"
)

print("Vectorstores created successfully!")