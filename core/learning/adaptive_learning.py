import logging
import json
from typing import List, Dict, Any, Optional

class AdaptiveLearning:
    """
    Analyzes system performance and adjusts behavior parameters over time.
    Enables the system to evolve and optimize based on interaction history.
    """
    def __init__(self, performance_log_path: str = "observability/performance_logs.json"):
        self.performance_log_path = performance_log_path
        self.performance_history = []
        self.system_parameters = {
            "retrieval_threshold": 0.5,
            "reasoning_depth": 3,
            "confidence_bias": 1.0
        }
        logging.info("AdaptiveLearning system initialized.")

    def record_system_performance(self, query: str, result: str, metrics: Dict[str, Any]):
        """
        Records the outcome of a query along with its performance metrics.
        """
        entry = {
            "query": query,
            "result_summary": result[:100],
            "metrics": metrics
        }
        self.performance_history.append(entry)
        logging.info(f"AdaptiveLearning: Recorded performance for query: '{query[:30]}...'")
        
        # Periodic pattern identification
        if len(self.performance_history) % 5 == 0:
            self.identify_patterns()

    def identify_patterns(self) -> List[str]:
        """
        Identifies recurring success or failure patterns in the performance history.
        """
        logging.info("AdaptiveLearning: Analyzing performance history for patterns...")
        patterns = []
        
        # Heuristic: Check for low accuracy trends
        low_accuracy_count = sum(1 for h in self.performance_history[-10:] if h["metrics"].get("accuracy", 1.0) < 0.6)
        if low_accuracy_count > 3:
            patterns.append("RETRIEVAL_SIGNAL_WEAK")
            logging.warning("AdaptiveLearning Pattern Detected: Poor retrieval signal in recent queries.")

        return patterns

    def adjust_system_parameters(self):
        """
        Dynamically adjusts system heuristics based on identified patterns.
        """
        patterns = self.identify_patterns()
        
        if "RETRIEVAL_SIGNAL_WEAK" in patterns:
            logging.info("AdaptiveLearning: Adjusting system parameters: Increasing retrieval_threshold.")
            self.system_parameters["retrieval_threshold"] += 0.05
            self.system_parameters["retrieval_threshold"] = min(self.system_parameters["retrieval_threshold"], 0.8)

        logging.info(f"AdaptiveLearning: Current System Parameters: {self.system_parameters}")
        return self.system_parameters

    def get_current_params(self) -> Dict[str, Any]:
        return self.system_parameters

if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO)
    learner = AdaptiveLearning()
    learner.record_system_performance("Test Query", "Test Result", {"accuracy": 0.4, "latency": 1.2})
    learner.record_system_performance("Test Query 2", "Test Result", {"accuracy": 0.4, "latency": 1.2})
    learner.record_system_performance("Test Query 3", "Test Result", {"accuracy": 0.4, "latency": 1.2})
    learner.record_system_performance("Test Query 4", "Test Result", {"accuracy": 0.4, "latency": 1.2})
    learner.record_system_performance("Test Query 5", "Test Result", {"accuracy": 0.4, "latency": 1.2})
    learner.adjust_system_parameters()
