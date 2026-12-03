
from fastapi import FastAPI
from pydantic import BaseModel
from app.rag_chain import ask_question

app = FastAPI(title="Customer Support AI API")

class ChatRequest(BaseModel):
    question: str

@app.get("/")
def home():
    return {"message": "Customer Support AI is running"}

@app.post("/chat")
def chat(request: ChatRequest):
    answer = ask_question(request.question)

    return {
        "question": request.question,
        "answer": answer
    }
