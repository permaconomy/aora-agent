from typing import Dict, List, Optional
from fireworks_client import FireworksClient
from task_profiler import TaskProfiler
from utility_engine import UtilityEngine
from settings import settings


class AORARouter:
    """The main brain that decides which model to use."""

    def __init__(self):
        self.client = FireworksClient()
        self.profiler = TaskProfiler()
        self.engine = UtilityEngine()

    def discover_models(self) -> List[str]:
        """Get the list of models we're allowed to use.

        Development: auto-discover from Fireworks API if ALLOWED_MODELS is empty.
        Production/Competition: require explicit ALLOWED_MODELS for reproducibility.
        """
        allowed = settings.model_list
        if allowed:
            print(f"[INFO] Using {len(allowed)} models from ALLOWED_MODELS")
            return allowed

        if settings.environment == "development":
            available = self.client.list_models()
            print(f"[INFO] Development mode — discovered {len(available)} models from Fireworks")
            return available

        raise RuntimeError(
            "ALLOWED_MODELS must be configured in production/competition mode. "
            "Set ENVIRONMENT=development to allow auto-discovery."
        )

    def route(self, prompt: str) -> Dict:
        """Route a prompt to the best model and return the result."""
        # Step 1: Profile the task
        profile = self.profiler.profile(prompt)
        print(f"[INFO] Task profile: {profile}")

        # Step 2: Discover available models
        models = self.discover_models()
        if not models:
            return {"error": "No models available", "prompt": prompt}

        # Step 3: Rank models by utility
        ranked = self.engine.rank_models(models, profile)
        if not ranked:
            return {"error": "Could not rank models", "prompt": prompt}

        # Step 4: Pick the best one
        best = ranked[0]
        print(f"[INFO] Selected model: {best['model_id']} (score: {best['score']})")

        # Step 5: Run inference
        result = self.client.infer(best["model_id"], prompt)
        if result is None:
            # Fallback to second best
            if len(ranked) > 1:
                best = ranked[1]
                print(f"[INFO] Fallback to: {best['model_id']}")
                result = self.client.infer(best["model_id"], prompt)

        # Step 6: Return everything
        return {
            "prompt": prompt,
            "selected_model": best["model_id"],
            "score": best["score"],
            "category": profile["category"],
            "complexity": profile["complexity"],
            "response": result or "[ERROR] All models failed",
            "explanation": f"Task categorized as '{profile['category']}'. "
                           f"Model '{best['model_id']}' scored {best['score']:.2f} "
                           f"(quality:{best['quality_score']}, speed:{best['speed_score']}, "
                           f"cost:{best['cost_score']}).",
            "alternatives": [r["model_id"] for r in ranked[1:4]],
        }
