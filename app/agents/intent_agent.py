from app.agents.base import BaseAgent
from app.graph.state import GraphState
from app.llm.prompts import INTENT_PROMPT
from app.models.retrieval import IntentResponse


class IntentAgent(BaseAgent):

    def run(self, state: GraphState):

        structured_llm = self.structured_llm(IntentResponse)

        response = structured_llm.invoke(
            [
                ("system", INTENT_PROMPT),
                ("human", state["query"]),
            ]
        )

        return {
            **state,
            'user_goal': response.user_goal,
            'entities': response.entities,
            'complexity': response.complexity,
        }