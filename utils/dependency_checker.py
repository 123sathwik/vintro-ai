import importlib.util
import sys

def check_dependencies():
    """
    Checks for the presence of required libraries and provides actionable feedback.
    """
    required_libraries = [
        "sentence_transformers",
        "torch",
        "transformers",
        "langchain",
        "chromadb"
    ]
    
    missing_libraries = []
    
    print("--- Vintro AI Dependency Check ---")
    
    for lib in required_libraries:
        # Special case for sentence-transformers which has a hyphen in pip but underscore in import
        import_name = lib.replace("-", "_")
        
        if importlib.util.find_spec(import_name) is None:
            print(f"Missing dependency: {lib}")
            missing_libraries.append(lib)
        else:
            print(f"Verified: {lib}")
            
    if missing_libraries:
        print("\n[!] WARNING: Some critical dependencies are missing.")
        print("To fix this, run the following command:")
        # Normalize names for pip install
        pip_names = [lib.replace("_", "-") if lib == "sentence_transformers" else lib for lib in missing_libraries]
        print(f"pip install {' '.join(pip_names)}")
        return False
    
    print("\nAll core dependencies are present.")
    return True

if __name__ == "__main__":
    check_dependencies()
