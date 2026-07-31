from langgraph.graph import StateGraph, START, END
from langgraph.constants import Send

from app.graph.state import GraphState

from app.agents.intent_agent import IntentAgent
from app.agents.planner_agent import PlannerAgent
from app.agents.knowledge_agent import KnowledgeAgent
from app.agents.sql_agent import SqlAgent
from app.agents.web_agent import WebAgent
from app.agents.evidence_processor import EvidenceProcessor
from app.agents.reflection_agent import ReflectionAgent
from app.agents.response_agent import ResponseAgent


# =====================================================
# Agent Instances
# =====================================================

intent_agent = IntentAgent()
planner_agent = PlannerAgent()

knowledge_agent = KnowledgeAgent()
sql_agent = SqlAgent()
web_agent = WebAgent()

evidence_processor = EvidenceProcessor()
reflection_agent = ReflectionAgent()
response_agent = ResponseAgent()


# =====================================================
# Routers
# =====================================================

def retrieval_router(state: GraphState):
    print("\n========== RETRIEVAL ROUTER ==========")
    print(state.keys())
    sends = []

    for step in state["retrieval_plan"]:
        sends.append(
            Send(
                step["agent"],
                {
                    "query": step["query"],
                    "retry_count": state["retry_count"],
                    "evidence": state["evidence"],
                },
            )
        )

    print("Router Output:", sends)
    print("=====================================\n")

    return sends


def reflection_router(state: GraphState):
    print("\n========== REFLECTION ROUTER ==========")
    if state["needs_retrieval"]:
        print("Routing -> planner")
        return "planner"

    print("Routing -> response")
    return "response"


# =====================================================
# Nodes
# =====================================================

def intent_node(state: GraphState):
    print("\nintent_node")
    return intent_agent.run(state)


def planner_node(state: GraphState):
    print("\nplanner_node")
    return planner_agent.run(state)


def knowledge_node(state: GraphState):
    print("\nknowledge_node")
    return knowledge_agent.run(state)


def sql_node(state: GraphState):
    print("\nsql_node")
    return sql_agent.run(state)


def web_node(state: GraphState):
    print("\nweb_node")
    print("Web node id:", id(state))
    return web_agent.run(state)


def evidence_processor_node(state: GraphState):
    print("\nevidence_processor_node")
    return evidence_processor.run(state)


def reflection_node(state: GraphState):
    print("\nreflection_node")
    return reflection_agent.run(state)


def response_node(state: GraphState):
    print("\nresponse_node")
    return response_agent.run(state)


# =====================================================
# Workflow
# =====================================================

def create_workflow():

    graph = StateGraph(GraphState)

    # Main
    graph.add_node("intent", intent_node)
    graph.add_node("planner", planner_node)

    # Retrieval
    graph.add_node("knowledge_agent", knowledge_node)
    graph.add_node("sql_agent", sql_node)
    graph.add_node("web_agent", web_node)

    # Post Processing
    graph.add_node("evidence_processor", evidence_processor_node)
    graph.add_node("reflection", reflection_node)
    graph.add_node("response", response_node)

    # =================================================
    # Flow
    # =================================================

    graph.add_edge(START, "intent")

    graph.add_edge("intent", "planner")

    # Planner decides dynamically
    graph.add_conditional_edges(
        "planner",
        retrieval_router,
        {
            "knowledge_agent": "knowledge_agent",
            "sql_agent": "sql_agent",
            "web_agent": "web_agent",
        },
    )

    # Fan-in
    graph.add_edge("knowledge_agent", "evidence_processor")
    graph.add_edge("sql_agent", "evidence_processor")
    graph.add_edge("web_agent", "evidence_processor")

    graph.add_edge("evidence_processor", "reflection")

    graph.add_conditional_edges(
        "reflection",
        reflection_router,
        {
            "planner": "planner",
            "response": "response",
        },
    )

    graph.add_edge("response", END)

    return graph