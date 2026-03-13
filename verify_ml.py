try:
    import torch
    import transformers
    import sentence_transformers
    print("SUCCESS: ML Dependencies verified.")
except ImportError as e:
    print(f"FAILURE: Missing dependency: {e}")
except Exception as e:
    print(f"FAILURE: Error during import: {e}")
