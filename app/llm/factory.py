print("Importing factory...")
from langchain_core.language_models.chat_models import BaseChatModel

from langchain_groq import ChatGroq
from langchain_openai import ChatOpenAI

from app.config.settings import settings


def get_llm() -> BaseChatModel:
    provider = settings.LLM_PROVIDER.lower()

    if provider == "groq":
        return ChatGroq(
            api_key=settings.GROQ_API_KEY,
            model=settings.LLM_MODEL,
            temperature=0,
        )

    elif provider == "openai":
        return ChatOpenAI(
            api_key=settings.LLM_API_KEY,
            model=settings.LLM_MODEL,
            temperature=0,
        )

    raise ValueError(f"Unsupported LLM provider: {provider}")