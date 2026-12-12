from fastapi import FastAPI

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