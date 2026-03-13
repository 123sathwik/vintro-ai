import logging
from typing import List, Dict, Any

class ContextCompressor:
    """
    Optimizes and compresses large context blocks to maximize information density 
    and minimize token usage for the reasoning engine.
    """
    def __init__(self, target_tokens: int = 1500):
        self.target_tokens = target_tokens
        logging.info(f"ContextCompressor initialized. Target context size: {target_tokens} tokens.")

    def compress_context(self, context: str) -> str:
        """
        Compresses the full context into a high-density summary.
        """
        logging.info("Compressing multi-source context...")
        
        # Simulated compression: Extracting first sentence of each paragraph or chunk
        paragraphs = [p.strip() for p in context.split('\n\n') if p.strip()]
        summarized_parts = []
        
        for p in paragraphs:
            # Simple heuristic: take the first 200 characters or first sentence
            summary_fragment = p.split('.')[0] + "."
            summarized_parts.append(summary_fragment)
            
        compressed = "\n".join(summarized_parts)
        logging.info(f"Context compressed from {len(context)} chars to {len(compressed)} chars.")
        return compressed

    def extract_key_points(self, context: str) -> List[str]:
        """
        Identifies and extracts critical fragments from the context.
        """
        logging.info("Extracting key points from context...")
        # Heuristic keywords for extraction
        keywords = ["significant", "crucial", "important", "fact", "result", "evidence"]
        sentences = context.replace('\n', ' ').split('.')
        
        key_points = []
        for s in sentences:
            if any(kw in s.lower() for kw in keywords):
                key_points.append(s.strip() + ".")
                
        return key_points[:5] # Limit to top 5 points

    def remove_irrelevant_information(self, context: str) -> str:
        """
        Identifies and removes low-signal or redundant fragments.
        """
        logging.info("Filtering irrelevant context fragments...")
        # Heuristic: Remove repetitive introductory phrases
        sentences = context.split('\n')
        filtered = [s for s in sentences if not any(phrase in s.lower() for phrase in ["as mentioned", "i will", "the following"])]
        
        return "\n".join(filtered)

    def optimize(self, context: str) -> str:
        """
        Orchestrates the context optimization flow.
        """
        logging.info("Beginning context optimization cycle...")
        
        # 1. Remove noise
        clean_context = self.remove_irrelevant_information(context)
        
        # 2. Extract key points for emphasis
        keys = self.extract_key_points(clean_context)
        header = "--- RELEVANT KEY POINTS ---\n" + "\n".join(keys) + "\n\n" if keys else ""
        
        # 3. Compress if too large
        if len(clean_context.split()) > self.target_tokens:
            final_context = header + self.compress_context(clean_context)
        else:
            final_context = header + clean_context
            
        logging.info("Context optimization successful.")
        return final_output if 'final_output' in locals() else final_context

if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO)
    compressor = ContextCompressor(target_tokens=10)
    sample_context = "This is a significant fact. It is very important. The following is some noise. As mentioned, AI is cool."
    print(f"\nOptimized Context:\n{compressor.optimize(sample_context)}")
