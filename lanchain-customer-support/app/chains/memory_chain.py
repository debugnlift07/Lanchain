
from langchain_openai import AzureChatOpenAI

from langchain_core.prompts import (
    ChatPromptTemplate,
    MessagesPlaceholder
)

from langchain_core.chat_history import InMemoryChatMessageHistory
from langchain_core.runnables.history import RunnableWithMessageHistory

from app.config import (
    azure_openai_endpoint,
    azure_openai_api_key,
    azure_openai_api_version,
    azure_openai_deployment
)

# 1. Initialize Azure GPT-5
llm = AzureChatOpenAI(
    azure_endpoint=azure_openai_endpoint,
    api_key=azure_openai_api_key,
    api_version=azure_openai_api_version,
    azure_deployment=azure_openai_deployment
)

# 2. Store conversations by session ID
store = {}

def get_session_history(session_id):
  if session_id not in store:
    print(f"Creating NEW memory: {session_id}")
    store[session_id] = InMemoryChatMessageHistory()
  else:
    print(f"LOADING EXISTING memory: {session_id}")
    history = store[session_id]
    print("Previous messages:", len(history.messages))
  return history

   
# 3. Create prompt with conversation history
prompt = ChatPromptTemplate.from_messages([
    ("system", "You are a helpful customer support assistant."),
    MessagesPlaceholder(variable_name="history"),
    ("human", "{question}")
])

# 4. Create chain
chain = prompt | llm

# 5. Add conversation memory
conversation = RunnableWithMessageHistory(
    chain,
    get_session_history,
    input_messages_key="question",
    history_messages_key="history"
)

# 6. First question
response1 = conversation.invoke(
    {"question": "What is the refund policy?"},
    config={"configurable": {"session_id": "user123"}}
)

print("AI:", response1.content)

# 7. Follow-up question
response2 = conversation.invoke(
    {"question": "What about packaging?"},
    config={"configurable": {"session_id": "user123"}}
)

print("AI:", response2.content)
