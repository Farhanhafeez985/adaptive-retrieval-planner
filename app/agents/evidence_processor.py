from copy import deepcopy

from app.agents.base import BaseAgent
from app.graph.state import GraphState


class EvidenceProcessor(BaseAgent):

    MIN_SCORE = 0.50
    TOP_K = 10

    SOURCE_WEIGHTS = {
        "postgresql": 1.00,
        "neo4j": 0.95,
        "documents": 0.90,
        "tavily": 0.80,
    }

    def run(self, state: GraphState):

        evidence = deepcopy(state.get("evidence", []))

        evidence = self.merge_duplicates(evidence)
        evidence = self.normalize_scores(evidence)
        evidence = self.apply_source_weights(evidence)
        evidence = self.filter_low_score(evidence)
        evidence = self.rank(evidence)
        evidence = self.top_k(evidence)

        return {
            "processed_evidence": evidence
        }

    def merge_duplicates(self, evidence):

        unique = {}

        for item in evidence:

            metadata = item.get("metadata", {})
            key = (
                item["source"],
                metadata.get("url"),
                item["content"],
            )

            if key not in unique:
                unique[key] = item

            elif item["score"] > unique[key]["score"]:
                unique[key] = item

        return list(unique.values())

    def normalize_scores(self, evidence):

        if not evidence:
            return evidence

        scores = [item["score"] for item in evidence]

        minimum = min(scores)
        maximum = max(scores)

        if minimum == maximum:
            return evidence

        for item in evidence:

            item["score"] = round(
                (item["score"] - minimum)
                /
                (maximum - minimum),
                3,
            )

        return evidence

    def apply_source_weights(self, evidence):

        for item in evidence:

            weight = self.SOURCE_WEIGHTS.get(
                item["source"],
                0.75,
            )

            item["score"] = round(
                item["score"] * weight,
                3,
            )

        return evidence

    def filter_low_score(self, evidence):

        return [
            item
            for item in evidence
            if item["score"] >= self.MIN_SCORE
        ]

    def rank(self, evidence):

        return sorted(
            evidence,
            key=lambda x: x["score"],
            reverse=True,
        )

    def top_k(self, evidence):

        return evidence[: self.TOP_K]