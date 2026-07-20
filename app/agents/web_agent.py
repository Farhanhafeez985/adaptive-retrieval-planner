from app.agents.base import BaseAgent
from app.graph.state import GraphState
from app.services.tavily import TavilyService


class WebAgent(BaseAgent):

    def __init__(self):
        super().__init__()
        self.tavily = TavilyService()

    def run(self, state: GraphState):
        print("🟠 Web Agent executing")
        result = self.tavily.search(
            query=state["query"],
            max_results=1,
        )
        evidence = []
        for item in result.get("results", []):
            evidence.append(
                {
                    "source": "tavily",
                    "content": item["content"],
                    "score": item.get("score", 0.8),
                    "metadata": {
                        "title": item["title"],
                        "url": item["url"],
                    },
                }
            )

        return {
            "evidence": evidence
        }