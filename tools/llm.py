import os
from dotenv import load_dotenv
from typing import Any
from langchain_openai import ChatOpenAI
from langchain_groq import ChatGroq

# Load environment variables from .env
load_dotenv()

def get_llm(temperature: float = 0) -> Any:
    """
    Initialize and return an LLM instance.
    Uses Groq if GROQ_API_KEY is present, otherwise falls back to OpenAI.
    """
    groq_key = os.getenv("GROQ_API_KEY")
    openai_key = os.getenv("OPENAI_API_KEY")

    if groq_key:
        return ChatGroq(
            model="llama-3.3-70b-versatile",
            temperature=temperature,
            groq_api_key=groq_key
        )
    elif openai_key:
        return ChatOpenAI(
            model="gpt-4o-mini",
            temperature=temperature,
            api_key=openai_key
        )
    else:
        raise ValueError("Neither GROQ_API_KEY nor OPENAI_API_KEY found in environment variables.")

# Reusable instance for the agents
llm = get_llm()
