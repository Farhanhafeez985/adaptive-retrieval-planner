from app.agents.base import BaseAgent
from app.models.retrieval import ReflectionResponse
from app.llm.prompts import REFLECTION_PROMPT


class ReflectionAgent(BaseAgent):

    MIN_CONFIDENCE = 0.70

    def run(self, state):

        llm = self.structured_llm(ReflectionResponse)

        response = llm.invoke(
            [
                ("system", REFLECTION_PROMPT),
                (
                    "human",
                    f"""
                        User Query:
                        {state["query"]}
                        
                        Current Retry:
                        {state["retry_count"]}
                        
                        Evidence:
                        
                        {state["processed_evidence"]}
                        """
                )
            ]
        )

        retry_count = state["retry_count"]
        max_retries = state["max_retries"]

        confidence = response.confidence

        if confidence >= self.MIN_CONFIDENCE:
            status = "success"
            needs_retrieval = False

        elif retry_count < max_retries:
            status = "retry"
            needs_retrieval = True

        else:
            status = "failed"
            needs_retrieval = False

        return {
            "confidence": confidence,
            "status": status,
            "needs_retrieval": needs_retrieval,
            "retry_count": retry_count + (1 if status == "retry" else 0),
            "reflection": response.reason,
            "reflection_feedback": response.model_dump(exclude={"confidence"}),
        }