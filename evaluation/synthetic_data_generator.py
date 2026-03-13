import logging
import json
import random
from typing import List, Dict, Any

class SyntheticDataGenerator:
    """
    Autonomously generates synthetic datasets for system training and benchmarking.
    Creates triples of (question, context, expected_answer) based on domain topics.
    """
    def __init__(self):
        logging.info("SyntheticDataGenerator initialized.")

    def generate_question(self, topic: str) -> Dict[str, Any]:
        """
        Generates a single synthetic question triple based on a topic.
        """
        logging.info(f"Generating synthetic data for topic: '{topic}'")
        
        # In a production environment, this would call an LLM (e.g., Llama or GPT)
        # to generate diverse and high-fidelity samples.
        
        contexts = [
            f"{topic} is a critical component in advanced AI systems, often used for optimization.",
            f"The architecture of {topic} allows for seamless parallel processing of large datasets.",
            f"Researchers have found that {topic} significantly reduces hallucination rates in LLMs."
        ]
        
        selected_context = random.choice(contexts)
        
        # Simulated generation
        return {
            "question": f"Why is {topic} important in the context of modern AI architecture?",
            "context": selected_context,
            "expected_answer": f"{topic} is important because it contributes to system optimization and reduction of errors."
        }

    def generate_dataset(self, topics: List[str], size_per_topic: int = 2) -> List[Dict[str, Any]]:
        """
        Generates a bulk dataset across multiple topics.
        """
        dataset = []
        logging.info(f"Generating synthetic dataset of total size {len(topics) * size_per_topic}...")
        
        for topic in topics:
            for _ in range(size_per_topic):
                dataset.append(self.generate_question(topic))
                
        return dataset

    def save_dataset(self, dataset: List[Dict[str, Any]], filename: str = "evaluation/benchmarks/synthetic_bench.json"):
        """
        Saves the generated dataset to a JSON file.
        """
        try:
            with open(filename, "w") as f:
                json.dump(dataset, f, indent=4)
            logging.info(f"Synthetic dataset saved successfully to {filename}")
        except Exception as e:
            logging.error(f"Failed to save synthetic dataset: {e}")

if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO)
    generator = SyntheticDataGenerator()
    topics_list = ["Knowledge Fusion", "Tree-of-Thought", "Context Compression"]
    my_dataset = generator.generate_dataset(topics_list, size_per_topic=1)
    
    for i, item in enumerate(my_dataset):
        print(f"\n--- Item {i+1} ---\nQ: {item['question']}\nC: {item['context']}\nA: {item['expected_answer']}")
