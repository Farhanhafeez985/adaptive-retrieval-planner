from app.graph.state import GraphState
from app.agents.base import BaseAgent


class KnowledgeAgent(BaseAgent):
    def run(self, state: GraphState):
        print("🔵 Knowledge Agent executing")
        return {
            "evidence": [
                {
                    "source": "neo4j",
                    "content": f"Graph result for query: {state['query']}",
                    "score": 0.9
                }
            ]
        }