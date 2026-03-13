import logging
import re
from typing import List, Dict, Any

class AnswerSynthesizer:
    """
    Combines, refines, and formats outputs from multiple reasoning systems 
    (ToT, Deep Reasoner, etc.) into a polished final response.
    """
    def __init__(self):
        logging.info("AnswerSynthesizer initialized.")

    def combine_reasoning_outputs(self, reasoning_outputs: List[str]) -> str:
        """
        Merges fragmented reasoning derivations into a single logical narrative.
        """
        logging.info(f"Synthesizing {len(reasoning_outputs)} reasoning blocks...")
        
        # Simple merging with separation
        combined = "\n\n".join([f"[System Output]: {out}" for out in reasoning_outputs if out])
        return combined

    def refine_answer(self, raw_answer: str) -> str:
        """
        Cleans up the answer for logical flow, brevity, and tone consistency.
        """
        logging.info("Refining final answer for optimal clarity and tone...")
        
        # Remove redundant markers and polish whitespace
        refined = raw_answer.strip()
        refined = re.sub(r' +', ' ', refined)
        refined = refined.replace('--- LEARNED PATTERNS ---', 'Note:')
        
        # simulated refinement
        if "[Verified Conf:" in refined:
            parts = refined.split("[Verified Conf:")
            refined = f"{parts[0].strip()}\n\n(Confidence Metadata: {parts[1].strip()}"
            
        logging.info("Answer refinement complete.")
        return refined

    def format_final_answer(self, final_answer: str) -> str:
        """
        Applies final formatting (Markdown, structured blocks) for user consumption.
        """
        logging.info("Formatting final response for user consumption...")
        
        header = "### Vintro AI Response\n"
        footer = "\n\n---\n*Synthesized by Vintro Reasoning Orchestrator*"
        
        return f"{header}{final_answer}{footer}"

    def synthesize_answer(self, best_answer, context=None):
        """
        Extracts and formats the final answer into the V2.0 structured template.
        """
        logging.info("Synthesizing final answer into V2.0 format...")
        
        if isinstance(best_answer, dict):
            answer = best_answer.get("answer", "")
            sources = best_answer.get("sources", [])
        else:
            answer = best_answer
            sources = []

        if not answer or len(str(answer).strip()) < 5:
            return "⚠️ The AI model returned an empty response."

        # Apply V2.0 Template
        summary = f"Summary: {str(answer).split('.')[0]}."
        explanation = f"Main Explanation:\n{answer}"
        points = "Key Points:\n• " + "\n• ".join(str(answer).split(". ")[1:4])
        
        source_block = ""
        if sources:
            source_block = "\n\nSources:\n" + "\n".join([f"* {s['title']} ({s['url']})" for s in sources])

        final_formatted = f"{summary}\n\n{explanation}\n\n{points}{source_block}"
        return final_formatted.strip()

    def synthesize(self, reasoning_blocks):
        """
        Legacy orchestrator for basic string joins.
        """
        if isinstance(reasoning_blocks, list):
            final_answer = "\n".join(str(x) for x in reasoning_blocks)
        else:
            final_answer = str(reasoning_blocks)

        return final_answer.strip()

if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO)
    synthesizer = AnswerSynthesizer()
    blocks = ["Step 1: Found context.", "Step 2: Logic matched."]
    ans = "The result is 42. [Verified Conf: 0.99]"
    
    print(f"\nFinal Synthetic Output:\n{synthesizer.synthesize(blocks, ans)}")
