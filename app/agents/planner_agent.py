from app.agents.base import BaseAgent
from app.graph.state import GraphState
from app.llm.prompts import PLANNER_PROMPT
from app.models.retrieval import PlannerResponse


class PlannerAgent(BaseAgent):

    def run(self, state: GraphState) -> GraphState:

        llm = self.structured_llm(PlannerResponse)

        response = llm.invoke(
            [
                ("system", PLANNER_PROMPT),
                (
                    "human",
                    f"""
                        User Query:
                        {state["query"]}
                        
                        User Goal:
                        {state["user_goal"]}
                        
                        Entities:
                        {state["entities"]}
                        
                        Complexity:
                        {state["complexity"]}
                        """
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