import sys
import os

# Ensure the project root is in the path for imports
sys.path.append(os.getcwd())

from core.router.model_router import route_query

def test_router():
    query = "write python code to reverse a string"
    print(f"Testing query: '{query}'")
    
    response = route_query(query)

    print("\nRouter test result:")
    print(response)

if __name__ == "__main__":
    test_router()
