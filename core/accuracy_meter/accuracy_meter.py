import logging
from typing import List

class AccuracyMeter:
    """
    Calculates the reliability and accuracy of AI-generated responses.
    """
    def __init__(self):
        logging.info("AccuracyMeter initialized.")

    def calculate_score(self, query: str, retrieved_docs: List[str], response: str) -> float:
        """
        Calculates a reliability score between 0.0 and 1.0.
        
        Args:
            query: The original user question.
            retrieved_docs: List of document chunks retrieved from RAG.
            response: The AI-generated answer.
            
        Returns:
            A normalized accuracy score.
        """
        logging.info("Calculating accuracy score...")
        
        # Heuristic 1: Retrieval Similarity (Did we find documents?)
        retrieval_score = 1.0 if retrieved_docs and len(retrieved_docs) > 0 else 0.4
        
        # Heuristic 2: Model Confidence (Simulated)
        # In a real scenario, this might come from logprobs or a separate grader model.
        confidence_score = 0.9  
        
        # Heuristic 3: Answer Consistency (Simulated)
        # Does the answer contain phrases from the query or documents?
        consistency_score = 0.85 if any(word.lower() in response.lower() for word in query.split() if len(word) > 3) else 0.6
        
        # Weighted Average
        final_score = (retrieval_score * 0.4) + (confidence_score * 0.3) + (consistency_score * 0.3)
        
        # Normalize to 0.0 - 1.0
        final_score = max(0.0, min(1.0, final_score))
        
        logging.info(f"Accuracy Score calculated: {final_score:.2f} (Retrieval: {retrieval_score}, Confidence: {confidence_score}, Consistency: {consistency_score})")
        
        return final_score

if __name__ == "__main__":
    # Internal test
    logging.basicConfig(level=logging.INFO)
    meter = AccuracyMeter()
    score = meter.calculate_score("What is Vintro?", ["Vintro is an AI."], "Vintro is an advanced AI system.")
    print(f"Test Score: {score}")
