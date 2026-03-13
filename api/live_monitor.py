from fastapi import FastAPI
from observability.live_stream.event_bus import get_events
import uvicorn

app = FastAPI(title="Vintro Live Monitoring API")

@app.get("/live-events")
async def live_events():
    """Returns all pending live events from the event bus."""
    return get_events()

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8001)
