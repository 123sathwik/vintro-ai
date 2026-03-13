import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from core.brain import VintroBrain

def test_v2_capabilities():
    brain = VintroBrain()
    
    print("\n--- Testing Conversational Memory ---")
    q1 = "latest news about NVIDIA CEO"
    print(f"User: {q1}")
    r1 = brain.process_query(q1)
    print(f"AI: {r1[:100]}...")
    
    q2 = "What is his net worth?"
    print(f"User: {q2}")
    r2 = brain.process_query(q2)
    print(f"AI: {r2[:100]}...")
    
    print("\n--- Testing V2.0 Output Formatting ---")
    if "Summary:" in r1 and "Sources:" in r1:
        print("✅ Structured formatting and citations detected.")
    else:
        print("❌ Formatting/Citations missing.")

if __name__ == "__main__":
    test_v2_capabilities()
