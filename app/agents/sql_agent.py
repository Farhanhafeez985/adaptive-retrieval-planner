from app.graph.state import GraphState
from app.agents.base import BaseAgent


class SqlAgent(BaseAgent):
    def run(self, state: GraphState):
        print("🟢 SQL Agent executing")

        return {
            "evidence": [
                {
                    "source": "postgresql",
                    "content": f"SQL result for query: {state['query']}",
                    "score": 0.85
                }
            ]
        }