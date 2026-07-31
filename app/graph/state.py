from typing import Annotated, Any, List, Literal, Optional, TypedDict
from operator import add

from app.models.retrieval import RetrievalStep


def evidence_reducer(old, new):
    if not new:
        return old
    unique = {}
    for item in old + new:
        key = (
            item["source"],
            item["metadata"].get("url"),
        )
        unique[key] = item
    return list(unique.values())

class Evidence(TypedDict):
    source: str
    content: str
    score: float
    metadata: dict[str, Any]


class GraphState(TypedDict):

    # =====================
    # User Input
    # =====================
    query: str
    retry_count: int
    max_retries: int

    # =====================
    # Intent Agent
    # =====================
    user_goal: Optional[
        Literal[
            "question_answering",
            "lookup",
            "summarization",
            "comparison",
            "analysis",
            "recommendation",
            "report_generation",
        ]
    ]

    entities: List[str]

    complexity: Optional[
        Literal[
            "simple",
            "medium",
            "complex"
        ]
    ]


    # =====================
    # Planner Agent
    # =====================
    retrieval_plan: List[RetrievalStep]

    execution_mode: Optional[
        Literal[
            "parallel",
            "sequential"
        ]
    ]


    # =====================
    # Retrieval Results
    # =====================
    # evidence: Annotated[
    #     List[Evidence],
    #     add
    # ]
    evidence: Annotated[
        List[Evidence],
        evidence_reducer
    ]

    processed_evidence: List[Evidence]

    confidence: float

    answer: Optional[str]
    needs_retrieval: bool
    reflection: str
    reflection_feedback: dict


    # =====================
    # Reflection Agent
    # =====================


    # =====================
    # Final Output
    # =====================