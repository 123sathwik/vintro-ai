import json
import os
import pandas as pd
from typing import List, Dict, Any

METRICS_PATH = "observability/performance_metrics/metrics_history.json"
EVAL_LOG_PATH = "observability/evaluations/eval_log.json"
GRAPH_DATA_PATH = "memory/knowledge_graph/graph_data.json"

def load_metrics() -> Dict[str, Any]:
    """Loads model performance metrics."""
    if os.path.exists(METRICS_PATH):
        try:
            with open(METRICS_PATH, "r") as f:
                return json.load(f)
        except Exception as e:
            print(f"Error loading metrics: {e}")
    return {}

def load_evaluations() -> List[Dict[str, Any]]:
    """Loads evaluation logs."""
    evals = []
    if os.path.exists(EVAL_LOG_PATH):
        try:
            with open(EVAL_LOG_PATH, "r") as f:
                for line in f:
                    if line.strip():
                        evals.append(json.loads(line))
        except Exception as e:
            print(f"Error loading evaluations: {e}")
    return evals

def get_latest_queries() -> pd.DataFrame:
    """Combines metrics history into a flat DataFrame for query activity."""
    metrics = load_metrics()
    all_history = []
    
    for model_name, data in metrics.items():
        history = data.get("history", [])
        for entry in history:
            entry["model"] = model_name
            all_history.append(entry)
            
    if not all_history:
        return pd.DataFrame(columns=["timestamp", "model", "accuracy", "latency", "tokens"])
        
    df = pd.DataFrame(all_history)
    df["timestamp"] = pd.to_datetime(df["timestamp"])
    return df.sort_values(by="timestamp", ascending=False)

def load_graph_stats() -> Dict[str, int]:
    """Loads knowledge graph statistics."""
    if os.path.exists(GRAPH_DATA_PATH):
        try:
            with open(GRAPH_DATA_PATH, "r") as f:
                data = json.load(f)
                return {
                    "nodes": len(data.get("nodes", {})),
                    "edges": len(data.get("edges", []))
                }
        except Exception as e:
            print(f"Error loading graph stats: {e}")
    return {"nodes": 0, "edges": 0}
