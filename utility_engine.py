
from typing import Dict, List
from settings import settings


class UtilityEngine:
    """Score each model based on how good it is for a given task."""

    # Default capability scores per model (will be improved over time)
    MODEL_CAPABILITIES = {
        "accounts/fireworks/models/llama-v3p1-405b-instruct": {
            "quality": 0.95, "speed": 0.4, "cost": 0.3, "factual": 0.95, "math": 0.90,
            "sentiment": 0.92, "summarization": 0.93, "ner": 0.90, "code_debug": 0.88,
            "logic": 0.92, "code_gen": 0.90,
        },
        "accounts/fireworks/models/llama-v3p1-70b-instruct": {
            "quality": 0.88, "speed": 0.6, "cost": 0.5, "factual": 0.88, "math": 0.82,
            "sentiment": 0.85, "summarization": 0.87, "ner": 0.84, "code_debug": 0.80,
            "logic": 0.83, "code_gen": 0.82,
        },
        "accounts/fireworks/models/llama-v3p1-8b-instruct": {
            "quality": 0.75, "speed": 0.9, "cost": 0.9, "factual": 0.75, "math": 0.65,
            "sentiment": 0.70, "summarization": 0.73, "ner": 0.68, "code_debug": 0.60,
            "logic": 0.65, "code_gen": 0.62,
        },
        "accounts/fireworks/models/mixtral-8x22b-instruct": {
            "quality": 0.85, "speed": 0.5, "cost": 0.4, "factual": 0.85, "math": 0.80,
            "sentiment": 0.83, "summarization": 0.84, "ner": 0.82, "code_debug": 0.78,
            "logic": 0.80, "code_gen": 0.80,
        },
        "accounts/fireworks/models/mixtral-8x7b-instruct": {
            "quality": 0.78, "speed": 0.7, "cost": 0.7, "factual": 0.78, "math": 0.70,
            "sentiment": 0.75, "summarization": 0.76, "ner": 0.72, "code_debug": 0.68,
            "logic": 0.72, "code_gen": 0.70,
        },
        "accounts/fireworks/models/deepseek-v3": {
            "quality": 0.92, "speed": 0.5, "cost": 0.35, "factual": 0.92, "math": 0.88,
            "sentiment": 0.90, "summarization": 0.91, "ner": 0.88, "code_debug": 0.85,
            "logic": 0.88, "code_gen": 0.87,
        },
    }

    DEFAULT_CAPABILITY = {
        "quality": 0.7, "speed": 0.6, "cost": 0.5, "factual": 0.7, "math": 0.6,
        "sentiment": 0.7, "summarization": 0.7, "ner": 0.6, "code_debug": 0.6,
        "logic": 0.6, "code_gen": 0.6,
    }

    def __init__(self, quality_weight=0.5, latency_weight=0.3, cost_weight=0.2):
        self.quality_weight = quality_weight
        self.latency_weight = latency_weight
        self.cost_weight = cost_weight

    def score_model(self, model_id: str, task_profile: Dict) -> Dict:
        """Give a model a score for a specific task."""
        caps = self.MODEL_CAPABILITIES.get(model_id, self.DEFAULT_CAPABILITY)

        category = task_profile.get("category", "factual")
        category_score = caps.get(category, caps["quality"])

        # Calculate final score
        score = (
            self.quality_weight * category_score
            + self.latency_weight * caps["speed"]
            + self.cost_weight * caps["cost"]
        )

        return {
            "model_id": model_id,
            "score": round(score, 4),
            "quality_score": caps["quality"],
            "speed_score": caps["speed"],
            "cost_score": caps["cost"],
            "category_match": category_score,
        }

    def rank_models(self, model_ids: List[str], task_profile: Dict) -> List[Dict]:
        """Score all models and return them ranked best to worst."""
        results = []
        for mid in model_ids:
            results.append(self.score_model(mid, task_profile))
        results.sort(key=lambda x: x["score"], reverse=True)
        return results
