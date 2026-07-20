from app.agents.base import BaseAgent
from app.graph.state import GraphState


class EvidenceProcessor(BaseAgent):

    MIN_SCORE = 0.5

    def run(self, state: GraphState):

        evidence = state["evidence"]

        evidence = self.merge_duplicates(evidence)
        # evidence = self.normalize_scores(evidence)
        evidence = self.filter_low_score(evidence)
        evidence = self.rank(evidence)

        return {
            "processed_evidence": evidence
        }

    def merge_duplicates(self, evidence):
        unique = {}
        for item in evidence:
            key = (
                item["source"],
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
        min_score = min(scores)
        max_score = max(scores)
        if min_score == max_score:
            return evidence
        for item in evidence:
            item["score"] = round(
                (item["score"] - min_score)
                /
                (max_score - min_score),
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