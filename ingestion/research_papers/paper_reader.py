import logging
import os
import re
from typing import Dict, List, Any, Optional

# Assuming pypdf is installed as per requirements.txt
try:
    from pypdf import PdfReader
except ImportError:
    PdfReader = None

class ResearchPaperReader:
    """
    Specialized reader for academic research papers.
    Extracts structured sections and generates concise summaries.
    """
    def __init__(self):
        logging.info("ResearchPaperReader initialized.")
        self.current_paper_text = ""
        self.sections = {}

    def load_paper(self, pdf_path: str) -> str:
        """
        Loads and extracts raw text from a research paper PDF.
        """
        logging.info(f"Loading research paper: {pdf_path}")
        if not os.path.exists(pdf_path):
            logging.error(f"Paper not found: {pdf_path}")
            return ""

        if PdfReader is None:
            logging.error("pypdf library not found. Cannot parse PDF.")
            return ""

        text = ""
        try:
            reader = PdfReader(pdf_path)
            for page in reader.pages:
                text += page.extract_text() + "\n"
            
            self.current_paper_text = text
            logging.info(f"Successfully loaded {len(reader.pages)} pages from {pdf_path}")
            return text
        except Exception as e:
            logging.error(f"Failed to load paper: {e}")
            return ""

    def extract_sections(self) -> Dict[str, str]:
        """
        Heuristically extracts standard academic sections (Abstract, Intro, Methods, Results, Conclusion).
        """
        if not self.current_paper_text:
            logging.warning("No paper text loaded. Call load_paper first.")
            return {}

        logging.info("Extracting structured sections from research paper...")
        
        # Standard academic section headers
        section_patterns = {
            "abstract": r"(?i)abstract",
            "introduction": r"(?i)introduction",
            "methods": r"(?i)(methods|methodology|experimental)",
            "results": r"(?i)(results|findings)",
            "discussion": r"(?i)discussion",
            "conclusion": r"(?i)conclusion",
            "references": r"(?i)references"
        }

        content = self.current_paper_text
        found_sections = {}
        
        # Find start positions of all headers
        header_positions = []
        for section, pattern in section_patterns.items():
            match = re.search(pattern, content)
            if match:
                header_positions.append((match.start(), section))

        # Sort by position in document
        header_positions.sort()

        # Extract context between headers
        for i, (pos, name) in enumerate(header_positions):
            start = pos
            end = header_positions[i+1][0] if i+1 < len(header_positions) else len(content)
            
            section_text = content[start:end].strip()
            # Clean up the header name from the start of the text
            section_text = re.sub(section_patterns[name], "", section_text, count=1).strip()
            found_sections[name] = section_text

        self.sections = found_sections
        logging.info(f"Extracted {len(found_sections)} sections: {list(found_sections.keys())}")
        return found_sections

    def summarize_paper(self) -> Dict[str, Any]:
        """
        Generates a structured summary of the research findings.
        """
        if not self.sections:
            self.extract_sections()

        logging.info("Generating paper summary...")
        
        summary = {
            "title": "Extracted Research Knowledge", # In a real system, we'd extract the title
            "key_objective": self.sections.get("abstract", "N/A")[:200] + "...",
            "methodology_summary": self.sections.get("methods", "N/A")[:300] + "...",
            "core_findings": self.sections.get("results", "N/A")[:300] + "...",
            "final_conclusion": self.sections.get("conclusion", "N/A")[:200] + "..."
        }
        
        return summary

if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO)
    reader = ResearchPaperReader()
    # Mocking for local test if pypdf is missing or for demo
    reader.current_paper_text = "ABSTRACT This paper explores AI. INTRODUCTION AI is big. METHODS We used Python. RESULTS It worked. CONCLUSION Success."
    sections = reader.extract_sections()
    print(f"\nExtracted Sections:\n{list(sections.keys())}")
    summary = reader.summarize_paper()
    print(f"\nSummary:\n{summary}")
