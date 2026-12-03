
from langchain_chroma import Chroma
from langchain_openai import AzureOpenAIEmbeddings

from app.config import (
     azure_openai_endpoint,
        azure_openai_api_key,
        azure_openai_api_version,
        azure_openai_embedding_deployment
)

import os
from dotenv import load_dotenv

load_dotenv()

embeddings = AzureOpenAIEmbeddings(
     azure_endpoint=azure_openai_endpoint,
        api_key=azure_openai_api_key,
        api_version=azure_openai_api_version,
        azure_deployment=azure_openai_embedding_deployment
)

# Connect to existing ChromaDB
vector_store = Chroma(
    collection_name="customer_support",
    persist_directory="./chroma_db",
    embedding_function=embeddings
)

# Create retriever
retriever = vector_store.as_retriever(
    search_kwargs={"k": 2}
)

# Search
question = "Can I get my money back?"

results = retriever.invoke(question)

for doc in results:
    print("\nRetrieved Document:")
    print(doc.page_content)
    print("Metadata:", doc.metadata)
