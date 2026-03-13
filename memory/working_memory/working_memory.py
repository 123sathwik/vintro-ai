import logging
from typing import Dict, Any, List, Optional

class WorkingMemory:
    """
    Volatile, short-term storage for the reasoning pipeline.
    Holds intermediate data like query, context chunks, and reasoning steps.
    """
    def __init__(self, max_items: int = 50):
        self.max_items = max_items
        self.buffer: List[Dict[str, Any]] = []
        logging.info(f"Working Memory initialized with limit of {max_items} items.")

    def add_context(self, label: str, data: Any):
        """
        Adds a labeled piece of data to the working memory.
        """
        if len(self.buffer) >= self.max_items:
            # Drop earliest item if overflow occurs (FIFO)
            removed = self.buffer.pop(0)
            logging.debug(f"Working Memory overflow: removed '{removed.get('label')}'")
            
        self.buffer.append({"label": label, "data": data})
        logging.info(f"Added to Working Memory: '{label}'")

    def retrieve_context(self, label: Optional[str] = None) -> Any:
        """
        Retrieves all data or a specific labeled item from the working memory.
        """
        if label:
            for item in reversed(self.buffer):
                if item["label"] == label:
                    return item["data"]
            return None
        
        # Return full snapshot if no label provided
        return {item["label"]: item["data"] for item in self.buffer}

    def clear_memory(self):
        """
        Purges all temporary data from the working memory.
        """
        self.buffer = []
        logging.info("Working Memory cleared.")

    def get_summary(self) -> str:
        """
        Returns a formatted string summary of the current working memory contents.
        """
        labels = [item["label"] for item in self.buffer]
        return f"Working Memory Buffer: {', '.join(labels)}"

if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO)
    wm = WorkingMemory(max_items=3)
    wm.add_context("query", "How does AI work?")
    wm.add_context("rag", "Context data...")
    wm.add_context("thoughts", ["step 1", "step 2"])
    wm.add_context("extra", "overflow item") # This should trigger pop of 'query'
    
    print(wm.get_summary())
    print(f"Retrieved thoughts: {wm.retrieve_context('thoughts')}")
