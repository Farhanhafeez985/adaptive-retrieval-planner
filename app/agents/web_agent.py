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

        existing = {
            (
                item["source"],
                item["metadata"].get("url"),
            )
            for item in state.get("evidence", [])
        }

        new_evidence = [
            item
            for item in evidence
            if (
                   item["source"],
                   item["metadata"].get("url"),
               ) not in existing
        ]
        print("State evidence length:", len(state.get("evidence", [])))
        print("=" * 50)
        print("Existing evidence:", len(state.get("evidence", [])))
        print("Retry:", state.get("retry_count"))
        print("=" * 50)
        print("Returned evidence:", len(new_evidence))
        return {
            "evidence": new_evidence
        }