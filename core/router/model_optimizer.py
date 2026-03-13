import logging
from typing import Dict, Any, Optional
from observability.performance_metrics.model_metrics import ModelMetrics

class ModelOptimizer:
    """
    Dynamically selects the best AI model based on historical performance metrics.
    """
    def __init__(self, metrics_tracker: ModelMetrics):
        self.metrics_tracker = metrics_tracker
        logging.info("ModelOptimizer initialized with performance-based routing.")

    def select_best_model(self, query_type: str) -> str:
        """
        Analyzes past model performance tokens and accuracy to select the best model for a query type.
        """
        logging.info(f"Optimizing model selection for query type: {query_type}...")
        
        stats = self.metrics_tracker.get_model_statistics()
        
        if not stats:
            logging.info("No historical metrics found. Falling back to default routing.")
            return self._get_default_for_type(query_type)

        best_model = None
        highest_accuracy = -1.0
        lowest_latency = float('inf')

        # Logic: Find model with highest accuracy. If tied, choose lowest latency.
        for model_name, model_stats in stats.items():
            acc = model_stats.get("avg_accuracy", 0.0)
            lat = model_stats.get("avg_latency", float('inf'))
            
            if acc > highest_accuracy:
                highest_accuracy = acc
                lowest_latency = lat
                best_model = model_name
            elif acc == highest_accuracy:
                if lat < lowest_latency:
                    lowest_latency = lat
                    best_model = model_name

        if best_model:
            logging.info(f"Optimizer selected {best_model} (Accuracy: {highest_accuracy}, Latency: {lowest_latency})")
            return best_model
            
        return self._get_default_for_type(query_type)

    def _get_default_for_type(self, query_type: str) -> str:
        """Fallback defaults if no metrics are available."""
        defaults = {
            "coding": "GPT-4o-Coding",
            "math_reasoning": "Llama-3-Reasoning",
            "document_question": "Mistral-Large-RAG",
            "general_knowledge": "GPT-4o-General",
            "conversation": "GPT-4o-Chat"
        }
        return defaults.get(query_type, "GPT-4o-General")

if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO)
    from observability.performance_metrics.model_metrics import ModelMetrics
    
    # Mock some data
    m = ModelMetrics(storage_path="./tmp_metrics_optimizer.json")
    m.log_model_response("Model_A", 0.9, 100, 1.5)
    m.log_model_response("Model_B", 0.95, 100, 1.2)
    
    optimizer = ModelOptimizer(m)
    best = optimizer.select_best_model("general")
    print(f"Optimal Model: {best}")
