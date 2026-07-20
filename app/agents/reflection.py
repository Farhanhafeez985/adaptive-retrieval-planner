from app.agents.base import BaseAgent
from app.graph.state import GraphState


class ReflectionAgent(BaseAgent):

    MIN_CONFIDENCE = 0.70

    def run(self, state):

        confidence = self.calculate_confidence(
            state["processed_evidence"]
        )

        retry_count = state.get("retry_count", 0)
        max_retries = state.get("max_retries", 2)

        needs_retrieval = (
            confidence < self.MIN_CONFIDENCE
            and retry_count < max_retries
        )

        return {
            "confidence": confidence,
            "needs_retrieval": needs_retrieval,
            "retry_count": retry_count + (1 if needs_retrieval else 0),
            "reflection": self.build_summary(
                confidence,
                retry_count,
                # max_retries,
            ),
        }

    def calculate_confidence(self, evidence):
        if not evidence:
            return 0.0
        scores = [item["score"] for item in evidence]
        return round(sum(scores) / len(scores), 2)


    def build_summary(self, confidence, needs_retrieval):
        if needs_retrieval:
            return "Evidence is insufficient."
        return "Enough evidence collected."