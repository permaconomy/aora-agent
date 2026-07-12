
import json
import sys
import time
from pathlib import Path
from router import AORARouter


def run_batch(input_path: str = "/input/tasks.json", output_path: str = "/output/results.json"):
    """Read tasks from file, process each one, write results to file.
    
    This is what Track 1 judges use to evaluate your submission.
    """
    print(f"[AORA] Reading tasks from: {input_path}")

    # Read input
    try:
        with open(input_path, "r") as f:
            tasks = json.load(f)
    except FileNotFoundError:
        print(f"[ERROR] Input file not found: {input_path}")
        sys.exit(1)
    except json.JSONDecodeError:
        print(f"[ERROR] Invalid JSON in input file")
        sys.exit(1)

    print(f"[AORA] Processing {len(tasks)} tasks...")

    # Initialize router
    router = AORARouter()
    
    # Process each task
    results = []
    start_time = time.time()
    
    for i, task in enumerate(tasks):
        prompt = task.get("prompt") or task.get("text") or task.get("input", "")
        task_id = task.get("id", f"task_{i}")
        
        print(f"[AORA] Task {i+1}/{len(tasks)}: {task_id}")
        
        result = router.route(prompt)
        results.append({
            "task_id": task_id,
            "prompt": prompt,
            "response": result.get("response", ""),
            "selected_model": result.get("selected_model", ""),
            "category": result.get("category", ""),
            "explanation": result.get("explanation", ""),
            "latency_ms": int((time.time() - start_time) * 1000),
        })
        
        # Reset timer for next task
        start_time = time.time()

    # Write output
    output_dir = Path(output_path).parent
    output_dir.mkdir(parents=True, exist_ok=True)
    
    with open(output_path, "w") as f:
        json.dump({"results": results}, f, indent=2)
    
    print(f"[AORA] Results written to: {output_path}")
    print(f"[AORA] Done! Processed {len(tasks)} tasks.")


if __name__ == "__main__":
    run_batch()
