from fastapi import FastAPI
from app.gemini import ask_gemini
from pydantic import BaseModel

class ChatRequest(BaseModel):
    question: str

app = FastAPI(
    title="FinPilot AI",
    description="AI-powered personal finance assistant",
    version="0.1.0"
)


@app.get("/")
def home():
    return {"message": "Welcome to FinPilot AI"}


@app.get("/health")
def health():
    return {"status": "UP"}


@app.post("/api/ai/chat")
def chat(request : ChatRequest):
    answer = ask_gemini(request.question)
    return {"answer":answer}