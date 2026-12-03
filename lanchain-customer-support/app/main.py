from langchain_openai import AzureChatOpenAI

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

response = llm.invoke("Hello, how are you?")

print(response.content)