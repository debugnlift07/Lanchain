from langchain_openai import AzureOpenAIEmbeddings

from app.config import (
    azure_openai_endpoint,
    azure_openai_api_key,
    azure_openai_api_version,
    azure_openai_embedding_deployment
)
import os
embeddings = AzureOpenAIEmbeddings(
    azure_endpoint=azure_openai_endpoint,
    api_key=azure_openai_api_key,
    api_version=azure_openai_api_version,
    azure_deployment=azure_openai_embedding_deployment
)

texts = [
    "Customers can request a refund within 7 days.",
    "Products must be unused for returns."
]

vectors = embeddings.embed_documents(texts)

print("Number of vectors:", len(vectors))
print("Vector dimensions:", len(vectors[0]))
print("First vector:", vectors[0][:5])
