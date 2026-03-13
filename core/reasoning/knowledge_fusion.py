import logging
import re
from typing import List, Dict, Any
from core.reasoning.context_ranker import ContextRanker

class KnowledgeFusion:
    """
    Intelligently combines information from RAG, Memory, Knowledge Graph, 
    and Model Responses to create an optimized, high-density context for reasoning.
    """
    def __init__(self):
        self.ranker = ContextRanker()
        logging.info("KnowledgeFusion system initialized.")

    def merge_contexts(self, context_list: List[str]) -> str:
        """
        Combines multiple context strings into a single unified block.
        """
        logging.info(f"Merging {len(context_list)} context sources...")
        raw_combined = "\n\n".join([c for c in context_list if c])
        return self.remove_duplicates(raw_combined)

    def remove_duplicates(self, context: str) -> str:
        """
        Removes redundant or overlapping information from the merged context.
        Uses a simple sentence-level deduplication heuristic.
        """
        logging.info("Removing redundant information from context...")
        
        # Split into sentences or lines
        sentences = re.split(r'(?<=[.!?]) +', context.replace('\n', ' '))
        seen = set()
        deduplicated = []
        
        for sentence in sentences:
            sentence = sentence.strip()
            if not sentence:
                continue
            # Simple normalization for comparison
            normalized = re.sub(r'\W+', '', sentence).lower()
            if normalized not in seen:
                seen.add(normalized)
                deduplicated.append(sentence)
                
        result = " ".join(deduplicated)
        logging.info(f"Deduplication complete. Reduced context size by {len(sentences) - len(deduplicated)} sentences.")
        return result

    def fuse(self, query: str, rag_context: str, memory_context: str, graph_context: str, lt_context: str) -> str:
        """
        High-level orchestration for context fusion.
        """
        logging.info("Starting Knowledge Fusion process...")
        
        # 1. Merge all sources
        all_fragments = [rag_context, memory_context, graph_context, lt_context]
        all_fragments = [f for f in all_fragments if f.strip()]
        
        # 2. Ranking and Filtering via ContextRanker
        ranked = self.ranker.rank_context_fragments(query, all_fragments)
        filtered_fragments = self.ranker.filter_low_relevance(ranked)
        
        # 3. Deduplication
        unified_context = "\n\n".join(filtered_fragments)
        final_context = self.remove_duplicates(unified_context)
        
        logging.info("Knowledge Fusion successful. Optimized context ready for generation.")
        return final_context

if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO)
    fusion = KnowledgeFusion()
    q = "Python requirements"
    c1 = "Python requires a runtime. Python is a programming language."
    c2 = "Check requirements.txt for Python dependencies. Python is a programming language."
    c3 = "Dependency management is key in Python."
    
    output = fusion.fuse(q, c1, c2, c3, "Other LT context")
    print(f"\nFused Output:\n{output}")
