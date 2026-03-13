import logging
from typing import List
from ingestion.pdf_reader.pdf_loader import load_pdf
from rag.document_loader.document_analyzer import DocumentAnalyzer
from memory.vector_store.vector_db import VectorMemory

class DocumentIngestor:
    """
    Coordinates the upgraded document ingestion pipeline:
    Load -> Analyze -> Store with Metadata.
    """
    def __init__(self, db_path: str = "./vintro_db"):
        self.analyzer = DocumentAnalyzer()
        self.memory = VectorMemory(db_path=db_path)
        logging.info("DocumentIngestor initialized.")

    def ingest_pdf(self, file_path: str):
        """
        Processes a PDF file and stores its content with rich metadata.
        """
        logging.info(f"Starting ingestion for: {file_path}")
        
        # 1. Load and Chunk
        chunks = load_pdf(file_path)
        if not chunks:
            logging.error(f"Failed to extract chunks from {file_path}")
            return
            
        # 2. Analyze and prepare metadata
        metadatas = []
        for chunk in chunks:
            analysis = self.analyzer.analyze(chunk)
            metadata = {
                "source": file_path,
                "topics": ", ".join(analysis["topics"]),
                "entities": ", ".join(analysis["entities"]),
                "summary": analysis["summary"]
            }
            metadatas.append(metadata)
            
        # 3. Store in Vector Memory
        logging.info(f"Storing {len(chunks)} analyzed chunks into vector database...")
        self.memory.store_documents(chunks, metadatas=metadatas)
        logging.info(f"Ingestion complete for {file_path}")

if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO)
    # This would require a real PDF to test fully
    ingestor = DocumentIngestor()
    print("DocumentIngestor ready. Run with a valid PDF path to test.")
