import logging
import re
from typing import List, Dict, Any

class ContextRanker:
    """
    Ranks retrieved context fragments based on their semantic relevance to the user query.
    """
    def __init__(self):
        logging.info("ContextRanker initialized.")

    def calculate_similarity(self, query: str, context_block: str) -> float:
        """
        Calculates a simple heuristic similarity score between the query and a context block.
        In a production environment, this would use cross-encoders or embedding cosine similarity.
        """
        query_words = set(re.findall(r'\w+', query.lower()))
        context_words = set(re.findall(r'\w+', context_block.lower()))
        
        if not query_words:
            return 0.0
            
        intersection = query_words.intersection(context_words)
        # Jaccard-like similarity for heuristic ranking
        score = len(intersection) / len(query_words)
        
        # Boost score if keywords appear in proximity (simulated)
        if any(word in context_block.lower() for word in ["critical", "key", "important", "fact"]):
            score += 0.1
            
        return min(score, 1.0)

    def rank_context_fragments(self, query: str, fragments: List[str]) -> List[Dict[str, Any]]:
        """
        Ranks a list of context fragments by relevance to the query.
        """
        logging.info(f"ContextRanker: Ranking {len(fragments)} fragments for query: '{query[:50]}'")
        
        ranked_list = []
        for frag in fragments:
            score = self.calculate_similarity(query, frag)
            ranked_list.append({
                "fragment": frag,
                "score": score
            })
            
        # Sort by score descending
        ranked_list.sort(key=lambda x: x["score"], reverse=True)
        return ranked_list

    def filter_low_relevance(self, ranked_fragments: List[Dict[str, Any]], threshold: float = 0.2) -> List[str]:
        """
        Removes fragments that fall below the relevance threshold.
        """
        filtered = [f["fragment"] for f in ranked_fragments if f["score"] >= threshold]
        logging.info(f"ContextRanker: Filtered {len(ranked_fragments) - len(filtered)} fragments below threshold {threshold}")
        return filtered

if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO)
    ranker = ContextRanker()
    q = "AI safety protocols"
    frags = [
        "This document discusses AI safety protocols in depth.",
        "The weather today is sunny with a chance of rain.",
        "Key facts about RAG and safety mechanisms."
    ]
    ranked = ranker.rank_context_fragments(q, frags)
    print(f"\nRanked Fragments:\n{ranked}")
