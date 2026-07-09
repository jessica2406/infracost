from fastapi import FastAPI
import random
import asyncio
from datetime import datetime

app = FastAPI(title = "User Service")

# Simulated metrics storage (will connect to DB next)
current_metrics = {}

def generate_metrics():
    return {
        "service" : "user_service",
        "cpu_percent": round(random.uniform(20,90),2),
        "memory_percent": round(random.uniform(30,75),2),
        "requests_per_min" : random.randint(10,500),
        "latency_ms": round(random.uniform(50,2000),2),
        "error_rate": round(random.uniform(0,0.05),4),
        "timestamp":datetime.utcnow().isoformat()
    }

@app.on_event("startup")
async def start_metrics_simulator():
    async def simulate():
        while True:
            global current_metrics
            current_metrics = generate_metrics()
            await asyncio.sleep(10)
    asyncio.create_task(simulate())

@app.get("/health")
def health():
    return {"status":"ok","service":"user-service"}

@app.get("/metrics")
def get_metrics():
    return current_metrics if current_metrics else {"message" : "warming up..."}


