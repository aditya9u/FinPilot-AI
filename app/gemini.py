import os

from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI

load_dotenv()

model = ChatGoogleGenerativeAI(
    model=os.environ["GEMINI_MODEL"]
)

def ask_gemini(question : str) -> str:
    response = model.invoke(question)
    return response.text

if __name__ == "__main__":
    answer = ask_gemini("What is personal finance");
    print(answer)
