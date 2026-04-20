from fastapi import FastAPI, HTTPException
from app.models import OptimizeRequest
from app.optimizer import optimize_load

app = FastAPI()


@app.get("/healthz")
def health():
    return {"status": "ok"}


@app.post("/api/v1/load-optimizer/optimize")
def optimize(req: OptimizeRequest):
    if len(req.orders) > 25:
        raise HTTPException(status_code=413, detail="Too many orders")

    result = optimize_load(req.truck, req.orders)
    return result