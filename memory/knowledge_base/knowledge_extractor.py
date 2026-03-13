import logging
import re
from typing import List, Dict, Any, Optional

class KnowledgeExtractor:
    """
    Extracts structured knowledge (facts, concepts, relationships) from raw text.
    Forms the semantic understanding layer for the Knowledge Base.
    """
    def __init__(self):
        logging.info("KnowledgeExtractor initialized.")

    def extract_facts(self, text: str) -> List[Dict[str, str]]:
        """
        Extracts atomic facts as Subject-Predicate-Object triplets.
        """
        logging.info("Extracting facts (triplets) from text...")
        # In a production system, this would use an LLM or an OpenIE model
        # For now, we use a regex-based heuristic for demonstration
        facts = []
        sentences = re.split(r'(?<=[.!?]) +', text)
        
        for s in sentences:
            # Simple heuristic for facts containing "is a" or "supports"
            if " is a " in s.lower():
                parts = s.lower().split(" is a ")
                facts.append({"subject": parts[0].strip(), "predicate": "is a", "object": parts[1].strip().rstrip(".")})
            elif " supports " in s.lower():
                parts = s.lower().split(" supports ")
                facts.append({"subject": parts[0].strip(), "predicate": "supports", "object": parts[1].strip().rstrip(".")})
                
        logging.info(f"Extracted {len(facts)} facts.")
        return facts

    def extract_concepts(self, text: str) -> List[str]:
        """
        Identifies key entities and theoretical concepts.
        """
        logging.info("Extracting core concepts from text...")
        # Heuristic: multi-word capitalized terms or technical keywords
        # For demo, we extract words longer than 8 characters that are frequent
        words = re.findall(r'\b\w{8,}\b', text)
        concepts = list(set([w.lower() for w in words if len(w) > 3]))
        
        logging.info(f"Identified {len(concepts)} potential concepts.")
        return concepts

    def extract_relationships(self, text: str) -> List[Dict[str, Any]]:
        """
        Detects causal, hierarchical, or associative relationships between concepts.
        """
        logging.info("Mapping semantic relationships...")
        relationships = []
        
        # Heuristic for causal links
        if " leads to " in text.lower():
            parts = text.lower().split(" leads to ")
            relationships.append({
                "source": parts[0].split()[-1],
                "type": "causal",
                "target": parts[1].split()[0]
            })
            
        logging.info(f"Mapped {len(relationships)} relationships.")
        return relationships

    def process_document(self, text: str) -> Dict[str, Any]:
        """
        Full suite extraction for a document.
        """
        return {
            "facts": self.extract_facts(text),
            "concepts": self.extract_concepts(text),
            "relationships": self.extract_relationships(text)
        }

if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO)
    extractor = KnowledgeExtractor()
    sample = "Vector Database is a storage system. High-dimensional indexing supports fast retrieval. Poor indexing leads to latency."
    results = extractor.process_document(sample)
    print(f"\nExtraction Results:\n{results}")
