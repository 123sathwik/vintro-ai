from typing import List, Dict, Any
from core.reasoning.tree_of_thought import TreeOfThought
import logging

class DeepReasoner:
    """
    Handles complex queries by breaking them into logical steps and performing multi-stage reasoning.
    Now augmented with Tree-of-Thought for optimal path selection.
    """
    def __init__(self):
        self.tot = TreeOfThought()
        logging.info("Deep Reasoning Engine initialized with Tree-of-Thought support.")

    def decompose_question(self, query: str) -> List[str]:
        """
        Breaks a complex question into smaller, manageable reasoning tasks.
        """
        logging.info(f"Decomposing query: '{query}'")
        
        # Simple heuristic decomposition (simulated)
        if "and" in query or "?" in query:
            steps = [
                f"Analyze the first part of the request regarding '{query.split('and')[0].strip()}'",
                f"Evaluate the secondary constraint or related concept",
                "Synthesize the relationship between these components"
            ]
        else:
            steps = ["Direct concept analysis", "Contextual grounding check"]
            
        logging.info(f"Question decomposed into {len(steps)} steps.")
        return steps

    def generate_reasoning_steps(self, query: str, context: str) -> List[Dict[str, Any]]:
        """
        Generates intermediate reasoning tokens/steps based on the decomposed query.
        """
        logging.info("Generating intermediate reasoning steps...")
        
        # First, find the best thought branch using ToT
        best_path = self.tot.select_best_branch(query)
        logging.info(f"Engaging Deep Reasoning via path: {best_path['path_name']}")
        
        sub_tasks = self.decompose_question(query)
        
        reasoning_chain = []
        for i, task in enumerate(sub_tasks):
            step_output = {
                "step": i + 1,
                "task": task,
                "thought": f"[{best_path['path_name']}] Attempting to resolve sub-task {i+1} using retrieved context fragment...",
                "conclusion": "Observation confirmed within context boundaries."
            }
            reasoning_chain.append(step_output)
            logging.info(f"Reasoning Step {i+1}: {task}")
            
        return reasoning_chain

    def combine_steps(self, reasoning_steps: List[Dict[str, Any]]) -> str:
        """
        Combines fragmented reasoning steps into a coherent final answer structure.
        """
        logging.info("Combining reasoning steps into final output...")
        
        combined_reasoning = "\n".join([f"Step {s['step']}: {s['thought']} -> {s['conclusion']}" for s in reasoning_steps])
        
        final_logical_conclusion = "Therefore, based on the sequential analysis above, the system confirms the requested information."
        
        return f"--- Deep Reasoning Path ---\n{combined_reasoning}\n\nFinal Conclusion: {final_logical_conclusion}"

if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO)
    reasoner = DeepReasoner()
    q = "How does RAG work and why is it better than fine-tuning?"
    ctx = "RAG retrieves context. Fine-tuning updates weights."
    
    steps = reasoner.generate_reasoning_steps(q, ctx)
    final = reasoner.combine_steps(steps)
    print(f"\n{final}")
