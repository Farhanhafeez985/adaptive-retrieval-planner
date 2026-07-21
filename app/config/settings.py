from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    APP_NAME: str = "Adaptive Multi-Agent Retrieval Planner"
    APP_VERSION: str = "0.1.0"

    LLM_PROVIDER: str = "groq"
    LLM_MODEL: str
    GROQ_API_KEY: str = ""

    TAVILY_API_KEY: str = ""

    NEO4J_URI: str = ""
    NEO4J_USERNAME: str = ""
    NEO4J_PASSWORD: str = ""

    POSTGRES_URL: str = ""

    LANGSMITH_API_KEY: str = ""
    LANGSMITH_TRACING: bool = False
    LANGSMITH_PROJECT: str = ""
    LANGSMITH_ENDPOINT: str = "https://api.smith.langchain.com"

    model_config = SettingsConfigDict(
        env_file=".env",
        extra="ignore",
    )


print("Loading settings...")
settings = Settings()
print("Settings loaded")