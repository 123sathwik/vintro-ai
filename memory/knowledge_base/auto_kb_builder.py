import logging
from typing import Dict, List, Any, Optional
from memory.knowledge_base.kb_manager import KnowledgeBaseManager
from memory.knowledge_base.knowledge_extractor import KnowledgeExtractor
from memory.knowledge_graph.graph_builder import KnowledgeGraphBuilder

class AutoKnowledgeBuilder:
    """
    Master orchestrator for semantic memory population.
    Automatically transforms documents into interlinked knowledge entities.
    """
    def __init__(self, kb_manager: KnowledgeBaseManager, graph_builder: KnowledgeGraphBuilder):
        self.kb_manager = kb_manager
        self.graph_builder = graph_builder
        self.extractor = KnowledgeExtractor()
        logging.info("AutoKnowledgeBuilder initialized.")

    def extract_knowledge(self, doc_text: str) -> Dict[str, Any]:
        """
        Uses the KnowledgeExtractor to mine semantic insights from a document.
        """
        logging.info("AutoKnowledgeBuilder: Extracting semantic knowledge...")
        return self.extractor.process_document(doc_text)

    def update_knowledge_graph(self, knowledge: Dict[str, Any]):
        """
        Synchronizes extracted insights with the Knowledge Graph.
        """
        logging.info("AutoKnowledgeBuilder: Updating Knowledge Graph with new insights...")
        
        # Integrate facts (triplets) into the graph
        for fact in knowledge.get("facts", []):
            subject = fact["subject"]
            predicate = fact["predicate"]
            obj = fact["object"]
            self.graph_builder.add_relation(subject, predicate, obj)

        # Integrate relationships
        for rel in knowledge.get("relationships", []):
            self.graph_builder.add_relation(rel["source"], rel["type"], rel["target"])

    def process_document(self, doc: Dict[str, Any]):
        """
        High-level orchestrator for document-to-knowledge transformation.
        """
        doc_text = doc.get("content", "")
        doc_id = doc.get("id", "unknown_doc")
        
        logging.info(f"AutoKnowledgeBuilder: Processing document {doc_id}...")
        
        # 1. Extract raw knowledge
        knowledge = self.extract_knowledge(doc_text)
        
        # 2. Store in Knowledge Base (Structured Storage)
        self.kb_manager.add_document(doc)
        
        # 3. Populate Knowledge Graph (Relational Mapping)
        self.update_knowledge_graph(knowledge)
        
        logging.info(f"AutoKnowledgeBuilder: Successfully processed document {doc_id}.")
        return knowledge

if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO)
    # Mocking for local test
    class MockKB:
        def add_document(self, d): pass
    class MockGraph:
        def add_relation(self, s, p, o): print(f"Added Graph Relation: {s} --[{p}]--> {o}")
        
    builder = AutoKnowledgeBuilder(MockKB(), MockGraph())
    sample_doc = {
        "id": "doc_001",
        "content": "Supercomputing is a field of study. Fast processors support simulation. High heat leads to failure."
    }
    builder.process_document(sample_doc)
