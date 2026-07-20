# 🧠 Adaptive Multi-Agent Retrieval Planner Architecture

## Overview

The **Adaptive Multi-Agent Retrieval Planner** is a production-oriented RAG architecture that treats retrieval as a planning problem rather than a fixed pipeline.

Instead of sending every query directly to semantic search, the system first understands **what the user wants to accomplish**, then creates an execution plan by selecting the most appropriate retrieval strategy. Multiple retrieval agents can execute independently or in parallel, after which the retrieved evidence is ranked, validated, and synthesized into a final response.

This architecture separates **business understanding** from **retrieval planning**, making it easier to extend, maintain, and optimize.

---

# High-Level Architecture

```text
                            ┌──────────────────────┐
                            │      User Query      │
                            └──────────┬───────────┘
                                       │
                                       ▼
                    ┌────────────────────────────────┐
                    │ Intent Classification Agent    │
                    │--------------------------------│
                    │ • Understand user goal         │
                    │ • Extract entities             │
                    │ • Estimate complexity          │
                    └──────────┬─────────────────────┘
                               │
                               ▼
                    ┌────────────────────────────────┐
                    │ Retrieval Planning Agent       │
                    │--------------------------------│
          ┌─────────│ Chooses one or more retrieval  │──────────┐
          │         │ strategies based on the query. │          │
          │         └─────────────────┬──────────────┘          │
          │                           │                         │
          │                           │                         │ 
          │                           │                         │ 
          ▼                           ▼                         ▼ 
         ┌────────────────┐   ┌────────────────┐   ┌────────────────┐
         │ Knowledge Agent│   │ SQL Agent      │   │ Web Agent      │
         │----------------│   │----------------│   │----------------│
         │ Graph Search   │   │ Structured DB  │   │ Live Search    │
         │ Vector Search  │   │ PostgreSQL     │   │ Tavily/SerpAPI │
         │ Hybrid Search  │   │                │   │                │
         │ Neo4j          │   │                │   │                │
         └──────┬─────────┘   └──────┬─────────┘   └──────┬─────────┘
                │                    │                    │
                └────────────────────┴────────────────────┘
                                     │
                                     ▼
               ┌────────────────────────────────────┐
               │ Evidence Ranking Agent             │
               │------------------------------------│
               │ • Merge evidence                   │
               │ • Remove duplicates                │
               │ • Rank relevance                   │
               │ • Authority & freshness scoring    │
               └──────────────┬─────────────────────┘
                              │
                              ▼
               ┌────────────────────────────────────┐
               │ Reflection / Confidence Agent      │
               │------------------------------------│
               │ • Validate evidence                │
               │ • Detect missing information       │
               │ • Retry if necessary               │
               │ • Generate confidence score        │
               └──────────────┬─────────────────────┘
                              │
                              ▼
                   ┌────────────────────────────┐
                   │      Final Response        │
                   │----------------------------│
                   │ • Answer                   │
                   │ • Citations                │
                   │ • Confidence Score         │
                   │ • Retrieval Trace          │
                   └────────────────────────────┘
```

---

# Agent Responsibilities

## 1. Intent Classification Agent

### Goal

Understand **what the user wants**, not **how to retrieve it**.

### Responsibilities

- Determine the user's task
- Extract important entities
- Estimate query complexity

### Example

**Input**

```
Compare our sales with current market trends.
```

**Output**

```json
{
  "task": "comparison",
  "entities": [
    "sales",
    "market trends"
  ],
  "complexity": "medium"
}
```

---

Another example

```
Summarize the employee leave policy.
```

Output

```json
{
  "task": "summarization",
  "entities": [
    "employee leave policy"
  ],
  "complexity": "simple"
}
```

---

## Supported Tasks

```
question_answering

lookup

summarization

comparison

analysis

recommendation

report_generation
```

---

# 2. Retrieval Planning Agent

The planner converts the business task into an execution plan.

It is the only component that understands the available retrieval agents.

Responsibilities

- Select retrieval agents
- Decide execution order
- Execute sequentially or in parallel
- Merge execution plans

---

### Example 1

Query

```
Summarize the leave policy.
```

Intent Output

```json
{
  "task": "summarization"
}
```

Planner Output

```text
Knowledge Agent
```

---

### Example 2

Query

```
Who reports to the CTO?
```

Planner Output

```text
Knowledge Agent (Graph Search)
```

---

### Example 3

Query

```
How many employees joined in 2025?
```

Planner Output

```text
SQL Agent
```

---

### Example 4

Query

```
Latest OpenAI announcements.
```

Planner Output

```text
Web Agent
```

---

### Example 5

Query

```
Compare our sales with market trends.
```

Planner Output

```text
SQL Agent

+

Web Agent

↓

Merge Results
```

---

### Example 6

Query

```
Find sales reports created by Finance discussing AI investments.
```

Planner Output

```text
Knowledge Agent

↓

Graph Filter

↓

Vector Search

↓

Return Results
```

---

# Retrieval Agents

## Knowledge Agent

Responsible for enterprise knowledge retrieval.

Capabilities

- Graph traversal
- Semantic search
- Hybrid graph + vector search

Technology

- Neo4j
- Neo4j Vector Index
- Cypher

---

## SQL Agent

Responsible for structured data retrieval.

Technology

- PostgreSQL

---

## Web Agent

Responsible for retrieving external and real-time information.

Technology

- Tavily

---

# Evidence Ranking Agent

Combines evidence returned by all retrieval agents.

Responsibilities

- Remove duplicates
- Merge evidence
- Rank relevance
- Score authority
- Score freshness
- Normalize confidence

---

# Reflection / Confidence Agent

Acts as the quality gate.

Questions

```
Do we have enough evidence?

Is another retrieval needed?

Are there conflicting facts?

Can this answer be trusted?
```

Possible Actions

```
Retry Retrieval

Rewrite Query

Merge Evidence

Generate Final Response
```

---

# Final Response

Returns

```text
Answer

Supporting Sources

Confidence Score

Retrieval Trace

Selected Retrieval Strategy
```

---

# Technology Stack

| Component | Technology |
|------------|------------|
| API | FastAPI |
| Agent Framework | LangGraph |
| LLM | OpenAI / Groq / Ollama |
| Knowledge Store | Neo4j (Graph + Vector Index) |
| SQL Database | PostgreSQL |
| Web Search | Tavily |
| Cache | Redis |
| Observability | Langfuse |

---

# Key Benefits

- Dynamic retrieval planning
- Separation of business understanding and retrieval execution
- Native Graph + Vector retrieval with Neo4j
- Parallel execution of retrieval agents
- Confidence-aware responses
- Reduced hallucinations through evidence validation
- Easily extensible architecture
- Production-ready design for enterprise AI systems