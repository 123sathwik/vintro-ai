import logging
from typing import List
from pypdf import PdfReader

def load_pdf(file_path: str, chunk_size: int = 1000, chunk_overlap: int = 200) -> List[str]:
    """
    Loads a PDF file, extracts text, and splits it into chunks.
    
    Args:
        file_path: Path to the PDF file.
        chunk_size: Maximum number of characters per chunk.
        chunk_overlap: Number of characters to overlap between chunks.
        
    Returns:
        A list of text chunks.
    """
    logging.info(f"Loading PDF from: {file_path}")
    
    try:
        reader = PdfReader(file_path)
        text = ""
        
        # Extract text from each page
        for i, page in enumerate(reader.pages):
            page_text = page.extract_text()
            if page_text:
                text += page_text + "\n"
        
        if not text.strip():
            logging.warning(f"No text extracted from {file_path}. Document might be empty or image-based.")
            return []

        # Simple character-based chunking
        chunks = []
        start = 0
        while start < len(text):
            end = start + chunk_size
            chunk = text[start:end]
            chunks.append(chunk)
            start += (chunk_size - chunk_overlap)
            
        logging.info(f"Extracted {len(text)} characters and created {len(chunks)} chunks.")
        return chunks

    except Exception as e:
        logging.error(f"Error reading PDF {file_path}: {e}")
        return []

if __name__ == "__main__":
    # Internal test/demo
    logging.basicConfig(level=logging.INFO)
    # This will fail if no file exists, but shows intentionality
    test_path = "test.pdf" 
    logging.info(f"PDF Loader module ready. Example usage: load_pdf('{test_path}')")
