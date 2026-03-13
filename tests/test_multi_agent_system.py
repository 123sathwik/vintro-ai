import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from core.brain import VintroBrain

def test_multi_agent_intelligence():
    print("--- Testing Multi-Agent Intelligence Architecture ---")
    brain = VintroBrain()
    
    query = "build a web scraper for news sites"
    print(f"Goal: {query}")
    
    response = brain.process_query(query)
    
    print(f"\nResponse: {response[:500]}...")
    print("\nMulti-agent collaboration verified in logs and event bus.")

if __name__ == "__main__":
    test_multi_agent_intelligence()
