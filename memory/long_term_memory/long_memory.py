import logging
import uuid
from typing import List, Dict, Any, Optional
import chromadb
from rag.embeddings.embedder import EmbeddingGenerator

class LongTermMemory:
    """
    Persistent semantic memory store for facts, learned insights, and user preferences.
    """
    def __init__(self, db_path: str = "./vintro_long_term_db"):
        self.client = chromadb.PersistentClient(path=db_path)
        self.embedder = EmbeddingGenerator()
        self.collection = self.client.get_or_create_collection(
            name="long_term_facts",
            metadata={"description": "Stores persistent facts and user preferences"}
        )
        logging.info(f"Long-Term Memory initialized at {db_path}")

    def store_fact(self, key: str, value: str, metadata: Optional[Dict[str, Any]] = None):
        """
        Stores an explicit fact or preference.
        """
        logging.info(f"Storing fact: '{key}'")
        
        doc_id = str(uuid.uuid4())
        # We embed the key/description for better retrieval
        embedding = self.embedder.generate_embeddings([key])[0]
        
        meta = metadata or {}
        meta.update({"key": key, "type": "fact"})
        
        self.collection.add(
            ids=[doc_id],
            embeddings=[embedding],
            documents=[value],
            metadatas=[meta]
        )
        logging.info(f"Fact stored successfully with ID: {doc_id}")

    def retrieve_fact(self, key: str) -> Optional[str]:
        """
        Retrieves a specific fact by its key using similarity.
        """
        results = self.search_memory(key, n_results=1)
        if results:
            return results[0]["fact"]
        return None

    def search_memory(self, query: str, n_results: int = 5) -> List[Dict[str, Any]]:
        """
        Performs similarity search across the long-term memory.
        """
        logging.info(f"Searching long-term memory for: '{query[:30]}...'")
        
        query_embedding = self.embedder.generate_embeddings([query])[0]
        
        results = self.collection.query(
            query_embeddings=[query_embedding],
            n_results=n_results
        )
        
        extracted = []
        if results["documents"] and results["documents"][0]:
            for i in range(len(results["documents"][0])):
                extracted.append({
                    "fact": results["documents"][0][i],
                    "metadata": results["metadatas"][0][i],
                    "distance": results["distances"][0][i]
                })
        
        # Filter for relatively close matches
        confident_matches = [m for m in extracted if m["distance"] < 0.5]
        logging.info(f"Found {len(confident_matches)} relevant long-term facts.")
        return confident_matches

if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO)
    ltm = LongTermMemory(db_path="./tmp_long_term_db")
    ltm.store_fact("User Name", "Admin")
    ltm.store_fact("Project Language", "Python 3.10")
    
    print(f"Direct Retrieval: {ltm.retrieve_fact('What is my name?')}")
    print(f"Search Results: {ltm.search_memory('tech stack')}")
