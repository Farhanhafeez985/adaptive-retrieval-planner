from app.agents.base import BaseAgent
from app.graph.state import GraphState
from app.llm.prompts import PLANNER_PROMPT
from app.models.retrieval import PlannerResponse


class PlannerAgent(BaseAgent):

    def run(self, state: GraphState) -> GraphState:

        llm = self.structured_llm(PlannerResponse)
        human_prompt = f"""
        User Query:
        {state["query"]}

        User Goal:
        {state["user_goal"]}

        Entities:
        {state["entities"]}

        Complexity:
        {state["complexity"]}

        Retry Count:
        {state["retry_count"]}

        Current Confidence:
        {state.get("confidence", 0)}

        Reflection:
        {state.get("reflection", "")}

        Reflection Feedback:
        {state.get("reflection_feedback", {})}

        Existing Evidence Count:
        {len(state.get("evidence", []))}
        """
        print(human_prompt)
        response = llm.invoke(
            [
                ("system", PLANNER_PROMPT),
                (
                    "human", human_prompt
                ),
            ]
        )

        return {
            **state,
            "execution_mode": response.execution_mode,
            "retrieval_plan": [
                step.model_dump()
                for step in response.retrieval_plan
            ],
        }