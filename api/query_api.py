from fastapi import FastAPI
import uvicorn
import sys
import os

# Add parent directory to path to allow importing core components
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from core.brain import VintroBrain

app = FastAPI(title="Vintro Query API")
brain = VintroBrain()

@app.post("/query")
async def ask_query(data: dict):
    """
    Handles AI query processing.
    Expects: {"query": "your question"}
    Returns: {"query": "...", "response": "..."}
    """
    query_text = data.get("query", "")
    if not query_text:
        return {"error": "No query provided"}
    
    print(f"[Query API] Processing: {query_text}")
    answer = brain.process_query(query_text)
    
    # V2.0 Streaming Support
    from core.streaming.response_streamer import ResponseStreamer
    streamer = ResponseStreamer()
    
    return {
        "query": query_text,
        "response": answer,
        "stream": list(streamer.stream(answer)),
        "final": answer
    }

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)
