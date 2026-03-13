import logging
import re
from typing import Dict, List, Any

class HallucinationDetector:
    """
    Dedicated module to detect hallucinations by checking grounding against retrieved context.
    """
    def __init__(self, threshold: float = 0.6):
        self.threshold = threshold
        logging.info(f"HallucinationDetector initialized with threshold: {self.threshold}")

    def detect_hallucination(self, answer: str, context: str) -> Dict[str, Any]:
        """
        Analyzes the answer for potential hallucinations.
        
        Args:
            answer: The AI generated response.
            context: The retrieved document content.
            
        Returns:
            Dictionary with 'hallucination' (bool) and 'score' (float).
        """
        logging.info("Starting hallucination detection analysis...")
        
        if not context or "No context available" in context:
            logging.warning("No context available for hallucination check.")
            return {"hallucination": True, "score": 0.0}

        # Step 1: Compare answer sentences with retrieved documents
        # Split answer into sentences
        sentences = [s.strip() for s in re.split(r'[.!?]\s+', answer) if s.strip()]
        context_words = set(re.findall(r'\w+', context.lower()))
        
        sentence_scores = []
        for sentence in sentences:
            sentence_words = set(re.findall(r'\w+', sentence.lower()))
            # Filter for meaningful words
            meaningful_words = {w for w in sentence_words if len(w) > 3}
            if not meaningful_words:
                continue
            
            overlap = meaningful_words.intersection(context_words)
            sent_score = len(overlap) / len(meaningful_words)
            sentence_scores.append(sent_score)
            
        # Step 2: Calculate overall similarity score
        avg_score = sum(sentence_scores) / len(sentence_scores) if sentence_scores else 0.0
        
        # Step 3: Flag hallucination if similarity < threshold
        is_hallucinating = avg_score < self.threshold
        
        result = {
            "hallucination": is_hallucinating,
            "score": round(avg_score, 2),
            "flagged_sentences_count": sum(1 for s in sentence_scores if s < self.threshold)
        }
        
        logging.info(f"Detection complete: Hallucination={result['hallucination']}, Score={result['score']}")
        return result

if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO)
    detector = HallucinationDetector()
    ctx = "The Tesla Model 3 has a range of 350 miles."
    good_ans = "A Tesla Model 3 can travel 350 miles on a charge."
    bad_ans = "The Tesla Model 3 can travel 500 miles and has a V8 engine."
    
    print(f"Good Answer: {detector.detect_hallucination(good_ans, ctx)}")
    print(f"Bad Answer: {detector.detect_hallucination(bad_ans, ctx)}")
