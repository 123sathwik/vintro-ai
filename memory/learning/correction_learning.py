import logging
import uuid
from typing import List, Dict, Any, Optional
import chromadb
from rag.embeddings.embedder import EmbeddingGenerator

class CorrectionLearner:
    """
    Learning module that records and retrieves user corrections to improve future responses.
    """
    def __init__(self, db_path: str = "./vintro_memory_db"):
        self.client = chromadb.PersistentClient(path=db_path)
        self.embedder = EmbeddingGenerator()
        self.collection = self.client.get_or_create_collection(
            name="learned_corrections",
            metadata={"description": "Stores user corrections for adaptive learning"}
        )
        logging.info(f"CorrectionLearner initialized. Collection: 'learned_corrections' at {db_path}")

    def record_correction(self, query: str, wrong_answer: str, correct_answer: str):
        """
        Records a correction pair for a given query.
        """
        logging.info(f"Recording correction for query: '{query[:50]}...'")
        
        correction_id = str(uuid.uuid4())
        # We store the query as the primary text for retrieval, 
        # but the content contains the correct answer.
        text_to_embed = query
        embedding = self.embedder.generate_embeddings([text_to_embed])[0]
        
        self.collection.add(
            ids=[correction_id],
            embeddings=[embedding],
            documents=[correct_answer],
            metadatas=[{
                "query": query,
                "wrong_answer": wrong_answer,
                "type": "correction",
                "timestamp": str(uuid.uuid1()) # Simple timestamp proxy
            }]
        )
        logging.info(f"Correction recorded successfully with ID: {correction_id}")

    def update_memory(self, correct_answer: str):
        """
        Placeholder for updating the broader memory system with a validated correct answer.
        """
        logging.info("Updating broader memory with validated correct answer.")
        # This could involve re-indexing or adding to a 'gold' dataset.
        pass

    def retrieve_learned_patterns(self, query: str, n_results: int = 1) -> List[Dict[str, Any]]:
        """
        Retrieves relevant learned corrections for a new query.
        """
        logging.info(f"Checking for learned patterns related to: '{query[:50]}...'")
        
        query_embedding = self.embedder.generate_embeddings([query])[0]
        
        results = self.collection.query(
            query_embeddings=[query_embedding],
            n_results=n_results
        )
        
        patterns = []
        if results["documents"] and results["documents"][0]:
            for i in range(len(results["documents"][0])):
                patterns.append({
                    "learned_answer": results["documents"][0][i],
                    "metadata": results["metadatas"][0][i],
                    "distance": results["distances"][0][i]
                })
                
        # Only return high-confidence matches (low distance)
        confident_patterns = [p for p in patterns if p["distance"] < 0.4]
        logging.info(f"Found {len(confident_patterns)} confident learned patterns.")
        return confident_patterns

if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO)
    learner = CorrectionLearner(db_path="./tmp_learning_db")
    
    # Test Recording
    learner.record_correction("What is the capital of France?", "Lyon", "Paris")
    
    # Test Retrieval
    patterns = learner.retrieve_learned_patterns("capital of France")
    for p in patterns:
        print(f"Match: {p['learned_answer']} (Distance: {p['distance']})")
