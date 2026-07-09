from fastapi import FastAPI
from sqlalchemy import create_engine, Column, Integer, Float, String, text
from sqlalchemy.orm import declarative_base, sessionmaker
import random
import asyncio
from datetime import datetime
import os

app = FastAPI(title="User Service")

# Database setup
DATABASE_URL = os.getenv("DATABASE_URL")
engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker(bind=engine)
Base = declarative_base()

# Database model
class Metric(Base):
    __tablename__ = "metrics"
    id = Column(Integer, primary_key=True)
    service_name = Column(String)
    cpu_percent = Column(Float)
    memory_percent = Column(Float)
    requests_per_min = Column(Integer)
    latency_ms = Column(Float)
    error_rate = Column(Float)

current_metrics = {}

def generate_and_store_metrics():
    global current_metrics
    current_metrics = {
        "service": "user-service",
        "cpu_percent": round(random.uniform(20, 90), 2),
        "memory_percent": round(random.uniform(30, 75), 2),
        "requests_per_min": random.randint(10, 500),
        "latency_ms": round(random.uniform(50, 2000), 2),
        "error_rate": round(random.uniform(0, 0.05), 4),
        "timestamp": datetime.utcnow().isoformat()
    }

    # Save to PostgreSQL
    db = SessionLocal()
    try:
        metric = Metric(
            service_name="user-service",
            cpu_percent=current_metrics["cpu_percent"],
            memory_percent=current_metrics["memory_percent"],
            requests_per_min=current_metrics["requests_per_min"],
            latency_ms=current_metrics["latency_ms"],
            error_rate=current_metrics["error_rate"]
        )
        db.add(metric)
        db.commit()
    finally:
        db.close()

@app.on_event("startup")
async def start_simulator():
    async def simulate():
        # Wait for PostgreSQL to be ready
        import time
        retries = 5
        while retries > 0:
            try:
                db = SessionLocal()
                db.execute(text("SELECT 1"))
                db.close()
                break
            except Exception:
                retries -= 1
                await asyncio.sleep(3)

        # Now start generating metrics
        while True:
            generate_and_store_metrics()
            await asyncio.sleep(10)

    asyncio.create_task(simulate())
    
@app.get("/health")
def health():
    return {"status": "ok", "service": "user-service"}

@app.get("/metrics")
def get_metrics():
    return current_metrics if current_metrics else {"message": "warming up..."}

@app.get("/metrics/history")
def get_history():
    db = SessionLocal()
    try:
        rows = db.query(Metric).filter(
            Metric.service_name == "user-service"
        ).order_by(Metric.id.desc()).limit(20).all()
        return [
            {
                "cpu_percent": r.cpu_percent,
                "memory_percent": r.memory_percent,
                "requests_per_min": r.requests_per_min,
                "latency_ms": r.latency_ms,
                "error_rate": r.error_rate
            } for r in rows
        ]
    finally:
        db.close()