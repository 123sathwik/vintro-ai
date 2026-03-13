import logging
import json
import os
from datetime import datetime
from typing import Dict, Any, List

class FailureAnalyzer:
    """
    Diagnostic engine to identify and categorize systemic failures in the AI pipeline.
    Helps in detecting whether failures occur due to context, reasoning, or grounding.
    """
    def __init__(self, log_dir: str = "observability/failures"):
        self.log_dir = log_dir
        if not os.path.exists(self.log_dir):
            os.makedirs(self.log_dir)
        logging.info(f"FailureAnalyzer initialized. Logging to {self.log_dir}")

    def detect_hallucination_failure(self, response: str, context: str, hallucination_score: float) -> Dict[str, Any]:
        """
        Analyzes if a response contains hallucinations based on provided metrics.
        """
        is_failure = hallucination_score > 0.4  # Threshold for failure
        report = {
            "type": "Hallucination",
            "is_failure": is_failure,
            "hallucination_score": hallucination_score,
            "details": "Response contains significant information not grounded in retrieved context." if is_failure else "Grounding within acceptable limits."
        }
        return report

    def detect_retrieval_failure(self, query: str, context: str) -> Dict[str, Any]:
        """
        Determines if a failure was caused by poor retrieval (empty or irrelevant context).
        """
        is_failure = len(context.strip()) < 50  # Very low context length as heuristic
        report = {
            "type": "Retrieval",
            "is_failure": is_failure,
            "details": "Insufficient or low-relevance context retrieved for the query." if is_failure else "Retrieval seems sufficient."
        }
        return report

    def detect_reasoning_failure(self, query: str, steps: List[str], final_answer: str) -> Dict[str, Any]:
        """
        Check for logical gaps or contradictions in the reasoning steps.
        """
        # In a real system, this might analyze coherence between steps.
        is_failure = len(steps) < 2  # Heuristic: lack of decomposition
        report = {
            "type": "Reasoning",
            "is_failure": is_failure,
            "details": "Insufficient reasoning steps generated to address query complexity." if is_failure else "Reasoning path followed successfully."
        }
        return report

    def record_failure_report(self, query: str, reports: List[Dict[str, Any]]):
        """
        Persists diagnostic failure reports for later analysis by the learning loop.
        """
        timestamp = datetime.now().isoformat()
        failure_data = {
            "timestamp": timestamp,
            "query": query,
            "failures": [r for r in reports if r.get("is_failure")]
        }
        
        if not failure_data["failures"]:
            return

        filename = os.path.join(self.log_dir, f"failure_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json")
        try:
            with open(filename, "w") as f:
                json.dump(failure_data, f, indent=4)
            logging.info(f"Failure report saved: {filename}")
        except Exception as e:
            logging.error(f"Failed to save failure report: {e}")

if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO)
    analyzer = FailureAnalyzer()
    
    # Mock analysis
    q = "What is Vintro's core logic?"
    h_rep = analyzer.detect_hallucination_failure("Vintro uses a magic wand.", "Vintro uses LLMs.", 0.8)
    r_rep = analyzer.detect_retrieval_failure(q, "Short context.")
    reasoning_rep = analyzer.detect_reasoning_failure(q, ["Step 1"], "Answer")
    
    analyzer.record_failure_report(q, [h_rep, r_rep, reasoning_rep])
