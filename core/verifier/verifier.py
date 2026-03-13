import logging
import re
from typing import Tuple
from core.verifier.hallucination_detector import HallucinationDetector

class AnswerVerifier:
    """
    Evaluates AI responses to detect and reduce hallucinations.
    Uses HallucinationDetector for granular grounding checks.
    """
    def __init__(self):
        self.detector = HallucinationDetector()
        logging.info("AnswerVerifier initialized with HallucinationDetector.")

    def verify_answer(self, query: str, context: str, response: str) -> Tuple[str, float]:
        """
        Verifies if the response is grounded in the provided context.
        """
        logging.info("Starting advanced answer verification...")
        
        # Use the specialized detector
        detection_result = self.detector.detect_hallucination(response, context)
        grounding_score = detection_result["score"]
        is_hallucinating = detection_result["hallucination"]
        
        verified_answer = response
        if is_hallucinating:
            logging.warning(f"Hallucination Detected: Score {grounding_score:.2f}")
            verified_answer = f"[HALLUCINATION WARNING] {response}"
            confidence_score = grounding_score
        else:
            logging.info(f"Verification successful. Grounding score: {grounding_score:.2f}")
            confidence_score = (grounding_score + 0.9) / 2
            
        return verified_answer, min(1.0, confidence_score)

if __name__ == "__main__":
    # Internal test
    logging.basicConfig(level=logging.INFO)
    verifier = AnswerVerifier()
    q = "What is Vintro?"
    ctx = "Vintro is a modular AI system built for advanced agents."
    resp = "Vintro is a system for agents."
    v_ans, conf = verifier.verify_answer(q, ctx, resp)
    print(f"Verified: {v_ans}\nConfidence: {conf}")
