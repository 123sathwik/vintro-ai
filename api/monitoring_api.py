from fastapi import FastAPI
from dashboard.data_loader import load_metrics, load_evaluations, get_latest_queries
import uvicorn

app = FastAPI(title="Vintro Monitoring API")

@app.get("/metrics")
async def metrics():
    return load_metrics()

@app.get("/evaluations")
async def evaluations():
    return load_evaluations()

@app.get("/latest_queries")
async def latest_queries():
    df = get_latest_queries()
    return df.to_dict(orient="records")

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)
