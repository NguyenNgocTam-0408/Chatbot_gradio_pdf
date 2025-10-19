from langchain_google_genai import ChatGoogleGenerativeAI
from src.config import GEMINI_MODEL

def load_model(api_key):
    return ChatGoogleGenerativeAI(model=GEMINI_MODEL, temperature=0.3, google_api_key=api_key)
