
from langchain_openai import AzureChatOpenAI
from langchain_core.prompts import ChatPromptTemplate

from app.config import (
    azure_openai_endpoint,
    azure_openai_api_key,
    azure_openai_api_version,
    azure_openai_deployment
)

llm = AzureChatOpenAI(
    azure_endpoint=azure_openai_endpoint,
    api_version=azure_openai_api_version,
    azure_deployment=azure_openai_deployment,
    api_key=azure_openai_api_key
)

# 1. Create reusable prompt template
prompt = ChatPromptTemplate.from_template(
    "You are a customer support assistant. Answer this question: {question}"
)

# 2. Create chain using LCEL
chain = prompt | llm

# 3. Invoke chain
response = chain.invoke({
    "question": "I received a damaged product. How can I request a refund?"
})

print(response.content)
