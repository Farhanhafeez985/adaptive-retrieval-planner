from typing import List, Literal

from pydantic import BaseModel, Field

class IntentResponse(BaseModel):
    user_goal: Literal[
    "question_answering",
    "lookup",
    "summarization",
    "comparison",
    "analysis",
    "recommendation",
    "report_generation",
    "fact_verification",
    "trend_analysis",
    "root_cause_analysis",
]

    entities: List[str]

    complexity: Literal['simple', 'medium', 'complex']



class RetrievalStep(BaseModel):
    agent: Literal[
        "knowledge_agent",
        "sql_agent",
        "web_agent",
    ]

    query: str = Field(
        description="The query this retrieval agent should execute."
    )

    description: str

    priority: int = 1


class PlannerResponse(BaseModel):
    execution_mode: Literal[
        "parallel",
        "sequential",
    ]

    retrieval_plan: List[RetrievalStep]

class ReflectionResponse(BaseModel):
    confidence: float = Field(ge=0, le=1)
    reason: str
    missing_information: list[str] = Field(default_factory=list)
    avoid_sources: list[str] = Field(default_factory=list)
    query_hint: str = ""