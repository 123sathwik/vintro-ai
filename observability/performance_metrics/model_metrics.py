import logging
import json
import os
from datetime import datetime
from typing import Dict, Any, List

class ModelMetrics:
    """
    Tracks and persists performance metrics for multiple AI models.
    """
    def __init__(self, storage_path: str = "observability/performance_metrics/metrics_history.json"):
        self.storage_path = storage_path
        self.metrics_data = self._load_metrics()
        logging.info(f"ModelMetrics initialized. Statistics stored at: {storage_path}")

    def _load_metrics(self) -> Dict[str, Any]:
        """Loads existing metrics from JSON if available."""
        if os.path.exists(self.storage_path):
            try:
                with open(self.storage_path, 'r') as f:
                    return json.load(f)
            except Exception as e:
                logging.error(f"Failed to load metrics file: {e}")
        return {}

    def _save_metrics(self):
        """Persists metrics to JSON."""
        try:
            os.makedirs(os.path.dirname(self.storage_path), exist_ok=True)
            with open(self.storage_path, 'w') as f:
                json.dump(self.metrics_data, f, indent=4)
        except Exception as e:
            logging.error(f"Failed to save metrics file: {e}")

    def log_model_response(self, model_name: str, accuracy: float, tokens: int, latency: float, hallucination: bool = False):
        """
        Logs an individual response metric for a specific model.
        """
        if model_name not in self.metrics_data:
            self.metrics_data[model_name] = {
                "total_requests": 0,
                "total_accuracy": 0.0,
                "total_tokens": 0,
                "total_latency": 0.0,
                "hallucinations_count": 0,
                "history": []
            }
        
        stats = self.metrics_data[model_name]
        stats["total_requests"] += 1
        stats["total_accuracy"] += accuracy
        stats["total_tokens"] += tokens
        stats["total_latency"] += latency
        if hallucination:
            stats["hallucinations_count"] += 1
            
        # Limit history to last 50 entries
        entry = {
            "timestamp": datetime.now().isoformat(),
            "accuracy": accuracy,
            "tokens": tokens,
            "latency": latency,
            "hallucination": hallucination
        }
        stats["history"].append(entry)
        if len(stats["history"]) > 50:
            stats["history"].pop(0)
            
        self._save_metrics()
        logging.info(f"Logged {model_name} metrics - Accuracy: {accuracy:.2f}, Latency: {latency:.4f}s")

    def get_model_statistics(self) -> Dict[str, Any]:
        """
        Returns aggregated statistics for all models.
        """
        summary = {}
        for model, stats in self.metrics_data.items():
            reqs = stats["total_requests"]
            if reqs > 0:
                summary[model] = {
                    "avg_accuracy": round(stats["total_accuracy"] / reqs, 2),
                    "avg_latency": round(stats["total_latency"] / reqs, 4),
                    "total_tokens": stats["total_tokens"],
                    "hallucination_rate": round(stats["hallucinations_count"] / reqs, 2),
                    "uptime_requests": reqs
                }
        return summary

if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO)
    metrics = ModelMetrics(storage_path="./tmp_metrics.json")
    metrics.log_model_response("GPT-4o", 0.95, 120, 1.2)
    metrics.log_model_response("Llama-3", 0.85, 150, 0.8, hallucination=True)
    print(json.dumps(metrics.get_model_statistics(), indent=2))
