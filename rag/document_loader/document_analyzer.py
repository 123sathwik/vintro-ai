import logging
import re
from typing import List, Dict, Any

class DocumentAnalyzer:
    """
    Analyzes document text to extract metadata like topics, summaries, and entities.
    """
    def __init__(self):
        logging.info("DocumentAnalyzer initialized.")

    def extract_topics(self, text: str) -> List[str]:
        """
        Extracts key topics from the text using keyword density heuristics.
        """
        logging.info("Extracting topics from text...")
        # Simple heuristic: find capitalized words or frequent nouns
        words = re.findall(r'\b[A-Z][a-z]{3,}\b', text)
        topics = list(set(words))[:5]
        logging.info(f"Extracted topics: {topics}")
        return topics

    def summarize_document(self, text: str) -> str:
        """
        Generates a concise summary of the document section.
        """
        logging.info("Generating section summary...")
        sentences = text.split('.')
        summary = sentences[0].strip() + "." if sentences else "No summary available."
        logging.info(f"Generated summary snippet: {summary[:50]}...")
        return summary

    def identify_entities(self, text: str) -> List[str]:
        """
        Identifies important entities (names, organizations, locations).
        """
        logging.info("Identifying entities...")
        # Regex for potential entities (Capitalized word sequences)
        entities = re.findall(r'\b[A-Z][a-z]+(?:\s+[A-Z][a-z]+)*\b', text)
        unique_entities = list(set(entities))[:5]
        logging.info(f"Identified entities: {unique_entities}")
        return unique_entities

    def analyze(self, text: str) -> Dict[str, Any]:
        """
        Performs full analysis and returns a metadata dictionary.
        """
        return {
            "topics": self.extract_topics(text),
            "summary": self.summarize_document(text),
            "entities": self.identify_entities(text)
        }

if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO)
    analyzer = DocumentAnalyzer()
    sample_text = "Vintro AI is developed by DeepMind. It specialize in RAG and Agentic workflows in London."
    print(analyzer.analyze(sample_text))
