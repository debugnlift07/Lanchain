
from langchain_openai import AzureChatOpenAI, AzureOpenAIEmbeddings
from langchain_chroma import Chroma
from langchain_core.prompts import ChatPromptTemplate

from app.config import (
    azure_openai_endpoint,
    azure_openai_api_key,
    azure_openai_api_version,
    azure_openai_deployment,
    azure_openai_embedding_deployment
)

# 1. Initialize GPT-5
llm = AzureChatOpenAI(
    azure_endpoint=azure_openai_endpoint,
    api_key=azure_openai_api_key,
    api_version=azure_openai_api_version,
    azure_deployment=azure_openai_deployment
)

# 2. Initialize embedding model
embeddings = AzureOpenAIEmbeddings(
    azure_endpoint=azure_openai_endpoint,
    api_key=azure_openai_api_key,
    api_version=azure_openai_api_version,
    azure_deployment=azure_openai_embedding_deployment
)

# 3. Connect to existing ChromaDB
vector_store = Chroma(
    collection_name="customer_support",
    persist_directory="./chroma_db",
    embedding_function=embeddings
)

# 4. Create retriever
retriever = vector_store.as_retriever(
    search_kwargs={"k": 3}
)

# 5. Create prompt template
prompt = ChatPromptTemplate.from_template("""
You are a customer support assistant.

Answer only using the following context.
If the answer is unavailable, say:
"I don't have this information in company policy."

Context:
{context}

Question:
{question}

Answer:
""")

# 6. Create RAG function
def ask_question(question):

    # Retrieve relevant documents
    documents = retriever.invoke(question)

    # Combine document content
    context = "\n\n".join(
        doc.page_content for doc in documents
    )

    # Build LCEL chain
    chain = prompt | llm

    # Generate answer
    response = chain.invoke({
        "context": context,
        "question": question
    })

    return response.content


# 7. Test RAG
if __name__ == "__main__":

    question = "Can I get my money back?"

    answer = ask_question(question)

    print("\nQuestion:", question)
    print("\nAI Answer:", answer)
