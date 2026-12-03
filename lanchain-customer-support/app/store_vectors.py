
from langchain_community.document_loaders import TextLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_openai import AzureOpenAIEmbeddings
from langchain_chroma import Chroma

from app.config import (
    azure_openai_endpoint,
    azure_openai_api_key,
    azure_openai_api_version,
    azure_openai_embedding_deployment
)

import os
from dotenv import load_dotenv

load_dotenv()

# 1. Load document
loader = TextLoader("documents/company_policy.txt", encoding="utf-8")
documents = loader.load()

# 2. Split document
splitter = RecursiveCharacterTextSplitter(
    chunk_size=100,
    chunk_overlap=20
)
chunks = splitter.split_documents(documents)

# 3. Create embedding model
embeddings = AzureOpenAIEmbeddings(
    azure_endpoint=azure_openai_endpoint,
    api_key=azure_openai_api_key,
    api_version=azure_openai_api_version,
    azure_deployment=azure_openai_embedding_deployment
)

# 4. Store vectors in ChromaDB
vector_store = Chroma.from_documents(
    documents=chunks,
    embedding=embeddings,
    collection_name="customer_support",
    persist_directory="./chroma_db"
)

print(f"Successfully stored {len(chunks)} chunks in ChromaDB!")
