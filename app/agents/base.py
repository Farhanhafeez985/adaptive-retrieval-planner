from langchain_core.language_models.chat_models import BaseChatModel

from app.llm.factory import get_llm


class BaseAgent:

    def __init__(self):
        self.llm: BaseChatModel = get_llm()

    def structured_llm(self, schema):
        return self.llm.with_structured_output(schema)