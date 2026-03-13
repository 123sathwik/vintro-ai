import logging
import re
from typing import Dict, Any, List

class QueryAnalyzer:
    """
    Intelligence layer that analyzes and classifies user queries.
    """
    def __init__(self):
        logging.info("QueryAnalyzer initialized.")
        self.keywords_map = {
            "coding": ["python", "javascript", "code", "function", "class", "debug", "refactor", "algorithm", "programming", "sql", "css", "html"],
            "math_reasoning": ["math", "logic", "calculate", "solve", "prove", "derivative", "integral", "equation", "formula", "square root"],
            "document_question": ["pdf", "document", "file", "reading", "summary", "ingest", "paper", "report"],
            "conversation": ["hello", "hi", "how are you", "who are you", "greetings", "thanks", "thank you", "bye"]
        }

    def analyze_query(self, query: str) -> Dict[str, Any]:
        """
        Analyzes the query and returns its type, complexity, and extracted keywords.
        """
        logging.info(f"Analyzing query: '{query}'")
        query_lower = query.lower()
        
        # 1. Classify query type
        detected_types = []
        for q_type, keywords in self.keywords_map.items():
            if any(kw in query_lower for kw in keywords):
                detected_types.append(q_type)
        
        query_type = detected_types[0] if detected_types else "general_knowledge"
        
        # 2. Extract keywords (simple heuristic)
        words = re.findall(r'\w+', query_lower)
        extracted_keywords = [w for w in words if len(w) > 4][:5]
        
        # 3. Score complexity
        complexity_score = min(len(words) / 10.0 + (0.3 if query_type != "conversation" else 0.0), 1.0)
        
        analysis = {
            "type": query_type,
            "complexity": round(complexity_score, 2),
            "keywords": extracted_keywords
        }
        
        logging.info(f"Query analysis complete: Type={query_type}, Complexity={analysis['complexity']}, Keywords={extracted_keywords}")
        return analysis

if __name__ == "__main__":
    # Internal test
    logging.basicConfig(level=logging.INFO)
    analyzer = QueryAnalyzer()
    print(analyzer.analyze_query("How do I write a fast fibonacci function in python?"))
    print(analyzer.analyze_query("Calculate the square root of 49."))
