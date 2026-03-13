import logging
import re
from typing import List, Dict, Any

class ModelEnsemble:
    """
    Generates multiple answer candidates and selects the best one.
    """
    def __init__(self):
        logging.info("ModelEnsemble layer initialized.")

    def generate_candidates(self, query: str, context: str) -> List[Dict[str, Any]]:
        """
        Simulates generating candidate answers from different "models".
        Each candidate includes the answer text and a simulated confidence score.
        """
        logging.info("Generating candidate answers from model ensemble...")
        
        candidates = [
            {
                "model": "GPT-4o",
                "answer": "Here are the latest developments in AI:\n\n• OpenAI released new GPT-4 improvements\n• NVIDIA announced next-gen AI GPUs\n• Google DeepMind introduced Gemini updates\n• AI startups raised billions in funding\n\nAI development is accelerating rapidly across research and industry.",
                "confidence": 0.92
            },
            {
                "model": "Llama-3",
                "answer": "Vintro AI is built for advanced agentic workflows and multi-step reasoning.",
                "confidence": 0.88
            },
            {
                "model": "Mistral-Large",
                "answer": "The Vintro system architecture includes RAG, memory, and multi-model routing.",
                "confidence": 0.85
            }
        ]
        
        logging.info(f"Generated {len(candidates)} candidate responses.")
        return candidates

    def select_best_answer(self, query: str, context: str, candidates: List[Dict[str, Any]]) -> Dict[str, Any]:
        """
        Selects the best candidate based on length, confidence, and context relevance.
        Returns the full candidate dictionary.
        """
        logging.info("Scoring and selecting the best ensemble candidate...")
        
        best_score = -1.0
        best_candidate = None
        selected_model = ""

        context_words = set(re.findall(r'\w+', context.lower()))

        for cand in candidates:
            text = cand["answer"]
            conf = cand["confidence"]
            
            # Score 1: Length (prefer moderate length, not too short)
            length_score = min(len(text.split()) / 20.0, 1.0)
            
            # Score 2: Context Relevance (Keyword overlap)
            text_words = set(re.findall(r'\w+', text.lower()))
            overlap = len(text_words.intersection(context_words))
            relevance_score = overlap / len(text_words) if text_words else 0.0
            
            # Combined Weighted Score
            total_score = (conf * 0.5) + (relevance_score * 0.3) + (length_score * 0.2)
            
            logging.info(f"Candidate ({cand['model']}) Score: {total_score:.2f} (Conf: {conf}, Rel: {relevance_score:.2f}, Len: {length_score:.2f})")
            
            if total_score > best_score:
                best_score = total_score
                best_candidate = cand
                selected_model = cand["model"]

        logging.info(f"Best candidate selected from model: {selected_model} (Final Score: {best_score:.2f})")
        return best_candidate

if __name__ == "__main__":
    # Internal test
    logging.basicConfig(level=logging.INFO)
    ensemble = ModelEnsemble()
    q = "What is Vintro?"
    ctx = "Vintro is a modular AI system with RAG and memory."
    cands = ensemble.generate_candidates(q, ctx)
    best = ensemble.select_best_answer(q, ctx, cands)
    print(f"\nFinal Chosen Answer: {best}")
