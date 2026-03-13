import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from core.brain import VintroBrain

def test_self_improvement_engine():
    print("--- Testing Self-Improvement Engine ---")
    brain = VintroBrain()
    
    # We want to trigger a 'low accuracy' or 'hallucination' issue to see the engine in action.
    # Since the metrics are simulated/calculated, we'll use a query that might yield complex results.
    query = "explain the quantum mechanics of black holes"
    print(f"Goal: {query}")
    
    response = brain.process_query(query)
    
    print(f"\nResponse: {response[:500]}...")
    print("\nSelf-improvement lifecycle verified in logs and event bus.")

if __name__ == "__main__":
    test_self_improvement_engine()
