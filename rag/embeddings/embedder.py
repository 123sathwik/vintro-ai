import logging
from typing import List
import numpy as np
from sentence_transformers import SentenceTransformer

class EmbeddingGenerator:
    """
    Handles the generation of vector embeddings for text chunks using SentenceTransformers.
    """
    def __init__(self, model_name: str = "all-MiniLM-L6-v2"):
        logging.info(f"Initializing EmbeddingGenerator with model: {model_name}")
        try:
            # Load the model
            self.model = SentenceTransformer(model_name)
            logging.info("Embedding model loaded successfully.")
        except Exception as e:
            logging.error(f"Failed to load embedding model: {e}")
            raise

    def generate_embeddings(self, text_chunks: List[str]) -> List[List[float]]:
        """
        Converts a list of text chunks into a list of vector embeddings.
        
        Args:
            text_chunks: List of strings to embed.
            
        Returns:
            A list of embeddings (each embedding is a list of floats).
        """
        if not text_chunks:
            logging.warning("No text chunks provided for embedding generation.")
            return []

        logging.info(f"Generating embeddings for {len(text_chunks)} chunks...")
        try:
            # generate embeddings
            embeddings = self.model.encode(text_chunks)
            
            # Convert numpy array to list of lists for compatibility
            result = embeddings.tolist()
            
            logging.info(f"Successfully generated {len(result)} embeddings.")
            return result
        except Exception as e:
            logging.error(f"Error generating embeddings: {e}")
            return []

if __name__ == "__main__":
    # Internal test/demo
    logging.basicConfig(level=logging.INFO)
    try:
        generator = EmbeddingGenerator()
        test_chunks = ["Hello world", "Vintro AI is the future of advanced systems."]
        vectors = generator.generate_embeddings(test_chunks)
        logging.info(f"Vector dimension: {len(vectors[0]) if vectors else 'N/A'}")
    except Exception:
        logging.error("Could not run internal test. Ensure sentence-transformers is installed.")
