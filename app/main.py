from fastapi import FastAPI

from app.config.settings import settings
from app.llm.factory import get_llm

app = FastAPI(
    title=settings.APP_NAME,
    version=settings.APP_VERSION,
)


@app.get("/")
def root():
    return {
        "status": "running",
        "app": settings.APP_NAME,
    }


@app.get("/health")
def health():
    llm = get_llm()

    return {
        "provider": settings.LLM_PROVIDER,
        "model": settings.LLM_MODEL,
        "llm": llm.__class__.__name__,
    }