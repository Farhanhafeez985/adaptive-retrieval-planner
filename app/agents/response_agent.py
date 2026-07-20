from app.agents.base import BaseAgent
from app.graph.state import GraphState
from app.llm.prompts import RESPONSE_PROMPT


class ResponseAgent(BaseAgent):

    def run(self, state: GraphState):

        print("🟢 Response Agent executing")

        evidence = "\n\n".join(
            [
                f"Source: {item['source']}\nContent: {item['content']}"
                for item in state["processed_evidence"]
            ]
        )

        response = self.llm.invoke(
            [
                ("system", RESPONSE_PROMPT),
                (
                    "human",
                    f"""
                        Question:
                        {state['query']}
                        
                        Evidence:
                        {evidence}
                        
                        Confidence:
                        {state['confidence']}
                        """
                ),
            ]
        )

        return {
            "answer": "response.content",
        }