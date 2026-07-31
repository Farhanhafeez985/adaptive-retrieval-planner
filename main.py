# from app.agents.intent import IntentAgent
# from app.agents.planner import PlannerAgent
#
#
# import os
#
# print(os.getcwd())
#
# intent_agent = IntentAgent()
# planner_agent = PlannerAgent()
#
# state = {
#     "query": "Compare our sales with market trends."
# }
#
# state = intent_agent.run(state)
# state = planner_agent.run(state)
#
# print(state)


#
# from app.graph.builder import workflow
#
#
# state = {
#     "query": "Compare our sales with market trends."
# }
#
# result = workflow.invoke(state)
#
# print(result)

# from app.config.langsmith import setup_langsmith
#
# setup_langsmith()

# from app.graph.builder import workflow
#
# state = {
#         "query": "what is the latest sales market trends.",
#         "retry_count": 0,
#         "max_retries": 2,
#         "evidence": [],
#         "processed_evidence": [],
#         "confidence": 0.0,
#         "needs_retrieval": True,
#     }
# result = workflow.invoke(state)
# print(result)


# input = "abcabcbb"
# seen = {}
# left= 0
# max_len = 0
# for right in range(len(input)):
#     if input[right] in seen and seen[input[right]] >= left:
#         left = seen[input[right]] + 1
#     else:
#         seen[input[right]] = right
#         max_len = max(max_len, right - left + 1)
# print(max_len)

s = "abcabcbb"
seen = {}
left = 0
ans = 0

for right, ch in enumerate(s):
    if ch in seen:
        left = max(left, seen[ch] + 1)
    seen[ch] = right
    ans = max(ans, right - left + 1)
print(ans)