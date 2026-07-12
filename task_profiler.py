
import re
from typing import Dict


class TaskProfiler:
    """Figure out what kind of task the prompt is asking for."""

    CATEGORIES = {
        "factual": ["what is", "define", "explain", "who was", "what does", "meaning of", "history of"],
        "math": ["calculate", "solve", "how much", "sum", "difference", "equation", "math", "arithmetic"],
        "sentiment": ["sentiment", "positive or negative", "emotion", "tone", "feeling of this"],
        "summarization": ["summarize", "summary", "condense", "tl;dr", "in short", "briefly"],
        "ner": ["entities", "person", "organization", "location", "date", "named entity"],
        "code_debug": ["debug", "bug", "fix this code", "error in", "broken code"],
        "logic": ["logic", "deduce", "reason", "puzzle", "if then", "therefore"],
        "code_gen": ["write a function", "generate code", "create a program", "implement"],
    }

    def profile(self, prompt: str) -> Dict:
        prompt_lower = prompt.lower()
        
        # Check each category
        scores = {}
        for category, keywords in self.CATEGORIES.items():
            score = sum(1 for kw in keywords if kw in prompt_lower)
            if score > 0:
                scores[category] = score

        # Pick the best match
        if scores:
            best = max(scores, key=scores.get)
        else:
            best = "factual"  # default

        return {
            "category": best,
            "complexity": "simple" if len(prompt) < 100 else "medium" if len(prompt) < 300 else "complex",
            "prompt_length": len(prompt),
        }
