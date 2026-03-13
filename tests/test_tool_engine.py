import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from core.brain import VintroBrain
import logging

def test_tools():
    logging.basicConfig(level=logging.INFO)
    brain = VintroBrain()
    
    # Test Calculator
    print("\n--- Testing Calculator ---")
    res1 = brain.process_query("calculate 20 * 40")
    print(f"Result: {res1}")
    assert res1 == "800", f"Expected 800, got {res1}"

    # Test Python Executor
    print("\n--- Testing Python Executor ---")
    res2 = brain.process_query('run python print("hello world")')
    print(f"Result: {res2}")
    assert "hello world" in res2, f"Expected 'hello world' in output, got {res2}"

    # Test Web Search
    print("\n--- Testing Web Search ---")
    res3 = brain.process_query("search AI news")
    print(f"Result: {res3}")
    assert "Web search results" in res3, f"Expected web search message, got {res3}"

    print("\nAll tool tests passed!")

if __name__ == "__main__":
    test_tools()
