import logging
import uuid
from typing import List, Dict, Any
import chromadb
from chromadb.config import Settings

class VectorMemory:
    """
    Handles storage and retrieval of document embeddings using ChromaDB.
    """
    def __init__(self, db_path: str = "./vintro_db", collection_name: str = "vintro_memory"):
        logging.info(f"Initializing VectorMemory at {db_path}...")
        try:
            self.client = chromadb.PersistentClient(path=db_path)
            self.collection = self.client.get_or_create_collection(name=collection_name)
            logging.info(f"Connected to ChromaDB collection: {collection_name}")
        except Exception as e:
            logging.error(f"Failed to initialize ChromaDB: {e}")
            raise

    def store_documents(self, text_chunks: List[str], metadatas: List[Dict[str, Any]] = None):
        """
        Stores a list of text chunks in the vector database.
        Note: If an embedding function isn't provided to the collection, 
        Chroma uses its default (sentence-transformers).
        """
        if not text_chunks:
            logging.warning("No text chunks provided for storage.")
            return

        logging.info(f"Storing {len(text_chunks)} chunks in VectorMemory...")
        
        ids = [str(uuid.uuid4()) for _ in text_chunks]
        
        try:
            self.collection.add(
                documents=text_chunks,
                metadatas=metadatas,
                ids=ids
            )
            logging.info("Documents successfully stored in vector database.")
        except Exception as e:
            logging.error(f"Error storing documents in ChromaDB: {e}")

    def search_similar(self, query: str, n_results: int = 3) -> List[str]:
        """
        Searches for similar documents based on the query string.
        """
        logging.info(f"Searching VectorMemory for: '{query}'...")
        
        try:
            results = self.collection.query(
                query_texts=[query],
                n_results=n_results
            )
            
            # Extract documents from results
            documents = results.get('documents', [[]])[0]
            logging.info(f"Found {len(documents)} similar document chunks.")
            return documents
        except Exception as e:
            logging.error(f"Error searching ChromaDB: {e}")
            return []

if __name__ == "__main__":
    # Internal test/demo
    logging.basicConfig(level=logging.INFO)
    try:
        memory = VectorMemory(db_path="./tmp_test_db")
        test_data = ["Vintro AI provides advanced RAG capabilities.", "The sky is blue due to Rayleigh scattering."]
        memory.store_documents(test_data)
        
        results = memory.search_similar("What is Vintro AI?")
        logging.info(f"Search results: {results}")
    except Exception as e:
        logging.error(f"Could not run internal test: {e}")
        logging.info("Ensure chromadb is installed in your environment.")
