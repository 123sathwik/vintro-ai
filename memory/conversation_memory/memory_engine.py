import logging
import chromadb
import uuid
from typing import List, Dict, Any, Optional
from rag.embeddings.embedder import EmbeddingGenerator

class MemoryEngine:
    """
    Manages persistent conversation memory using vector embeddings.
    Allows for storage and semantic retrieval of past interactions.
    """
    def __init__(self, db_path: str = "./vintro_memory_db"):
        self.client = chromadb.PersistentClient(path=db_path)
        self.embedder = EmbeddingGenerator()
        
        # Create or get the collection for conversation history
        self.collection = self.client.get_or_create_collection(
            name="conversation_history",
            metadata={"description": "Stores past user-AI interactions for persistent learning"}
        )
        logging.info(f"MemoryEngine initialized. Collection: 'conversation_history' at {db_path}")

    def store_interaction(self, query: str, answer: str, metadata: Optional[Dict[str, Any]] = None):
        """
        Stores a single user-AI interaction in the vector database.
        """
        logging.info(f"Storing interaction in persistent memory: {query[:50]}...")
        
        interaction_id = str(uuid.uuid4())
        combined_text = f"User: {query}\nAI: {answer}"
        
        # In a real system, we'd use the embedder here. 
        # ChromaDB can handle embedding if we don't provide them, 
        # but we'll stick to our generator patterns.
        embedding = self.embedder.generate_embeddings([combined_text])[0]
        
        self.collection.add(
            ids=[interaction_id],
            embeddings=[embedding],
            documents=[combined_text],
            metadatas=[metadata or {"query": query, "type": "interaction"}]
        )
        logging.info(f"Interaction stored successfully with ID: {interaction_id}")

    def retrieve_similar_interactions(self, query: str, n_results: int = 3) -> List[str]:
        """
        Retrieves top N similar past interactions based on the current query.
        """
        logging.info(f"Retrieving similar past interactions for: {query[:50]}...")
        
        query_embedding = self.embedder.generate_embeddings([query])[0]
        
        results = self.collection.query(
            query_embeddings=[query_embedding],
            n_results=n_results
        )
        
        interactions = results.get("documents", [[]])[0]
        logging.info(f"Found {len(interactions)} relevant past interactions.")
        return interactions

if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO)
    memory = MemoryEngine(db_path="./tmp_memory_db")
    
    # Test Storage
    memory.store_interaction("How do I fix a Python NameError?", "Check if the variable is defined before use.")
    
    # Test Retrieval
    past = memory.retrieve_similar_interactions("Python errors")
    for i, interaction in enumerate(past):
        print(f"\nResult {i+1}:\n{interaction}")
