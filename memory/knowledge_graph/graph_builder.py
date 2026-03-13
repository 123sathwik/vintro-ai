import logging
import json
import os
from typing import Dict, List, Set, Any, Optional

class KnowledgeGraphBuilder:
    """
    Builds and manages a structured knowledge graph of entities and their relationships.
    """
    def __init__(self, storage_path: str = "memory/knowledge_graph/graph_data.json"):
        self.storage_path = storage_path
        self.graph: Dict[str, Dict[str, Any]] = self._load_graph()
        logging.info(f"KnowledgeGraphBuilder initialized. Data stored at: {storage_path}")

    def _load_graph(self) -> Dict[str, Dict[str, Any]]:
        """Loads the graph from a JSON file if it exists."""
        if os.path.exists(self.storage_path):
            try:
                with open(self.storage_path, 'r') as f:
                    return json.load(f)
            except Exception as e:
                logging.error(f"Failed to load knowledge graph: {e}")
        return {"nodes": {}, "edges": []}

    def _save_graph(self):
        """Persists the graph to a JSON file."""
        try:
            os.makedirs(os.path.dirname(self.storage_path), exist_ok=True)
            with open(self.storage_path, 'w') as f:
                json.dump(self.graph, f, indent=4)
        except Exception as e:
            logging.error(f"Failed to save knowledge graph: {e}")

    def add_entity(self, entity_name: str, entity_type: str = "Concept", metadata: Optional[Dict[str, Any]] = None):
        """Adds a node (entity) to the knowledge graph."""
        if entity_name not in self.graph["nodes"]:
            self.graph["nodes"][entity_name] = {
                "type": entity_type,
                "metadata": metadata or {},
                "mentions": 1
            }
            logging.info(f"Added new entity to graph: {entity_name} ({entity_type})")
        else:
            self.graph["nodes"][entity_name]["mentions"] += 1
            logging.info(f"Updated entity mention count: {entity_name}")
        self._save_graph()

    def add_relation(self, entity1: str, relation: str, entity2: str, metadata: Optional[Dict[str, Any]] = None):
        """Adds a directed edge (relationship) between two entities."""
        # Ensure both entities exist
        self.add_entity(entity1)
        self.add_entity(entity2)
        
        edge = {
            "source": entity1,
            "relation": relation,
            "target": entity2,
            "metadata": metadata or {}
        }
        
        # Avoid duplicate edges
        if edge not in self.graph["edges"]:
            self.graph["edges"].append(edge)
            logging.info(f"Added relation: {entity1} --({relation})--> {entity2}")
            self._save_graph()

    def learn_from_text(self, text):
        """
        Dynamically extracts potential entities from text to evolve the knowledge graph.
        """
        words = text.split()
        entities = [w.strip(".,!?:;\"") for w in words if len(w) > 5]
        for entity in entities:
            self.add_entity(entity)

    def query_graph(self, concept: str) -> Dict[str, Any]:
        """Retrieves an entity and all its connected relationships."""
        logging.info(f"Querying knowledge graph for concept: {concept}")
        
        if concept not in self.graph["nodes"]:
            return {"error": f"Concept '{concept}' not found in graph."}
            
        connections = [e for e in self.graph["edges"] if e["source"] == concept or e["target"] == concept]
        
        return {
            "entity": self.graph["nodes"][concept],
            "connections": connections
        }

if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO)
    builder = KnowledgeGraphBuilder(storage_path="./tmp_graph.json")
    
    # Test Building
    builder.add_entity("Vintro AI", "System")
    builder.add_entity("RAG", "Architecture")
    builder.add_relation("Vintro AI", "uses", "RAG")
    builder.add_relation("Vintro AI", "developed in", "Python")
    
    # Test Querying
    result = builder.query_graph("Vintro AI")
    print(json.dumps(result, indent=2))
