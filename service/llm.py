import os
from dotenv import load_dotenv
from langchain_mistralai import ChatMistralAI
from langchain_groq import ChatGroq

def groq_llm():
    load_dotenv()
    return ChatGroq(
        model="llama-3.3-70b-versatile",
        api_key=os.getenv("GROQ_API_KEY"),
        temperature=0
    )

def mistral_llm():
    load_dotenv()
    return ChatMistralAI(
        model="mistral-7b-instruct-v0.1.Q4_0.gguf",
        api_key=os.getenv("MISTRAL_API_KEY"),
        temperature=0
    )