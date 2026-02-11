import psutil
import os
from fastapi import FastAPI
from datetime import datetime, timezone

from app.config import APP_NAME, APP_VERSION, AUTHOR
from app.schemas import EchoRequest


app = FastAPI(title=APP_NAME)


@app.get("/health")
def health():
    return {"status": "ok"}


@app.get("/time")
def time():
    return {"utc": datetime.now(timezone.utc).isoformat()}

@app.get("/version")
def info():
    return {"version": APP_VERSION,
            "name": APP_NAME,
            "author": AUTHOR
            }

@app.get("/metrics")
def metrics():
    cpu = psutil.cpu_percent(interval=0.2)
    mem = psutil.virtual_memory()
    disk = psutil.disk_usage("/")
    return {
        "cpu_percent": cpu,
        "ram_percent": mem.percent,
        "ram_total_mb": round(mem.total / 1024 / 1024, 2),
        "ram_used_mb": round(mem.used / 1024 / 1024, 2),

        "disk_percent": disk.percent,
        "disk_total_gb": round(disk.total / 1024 / 1024 / 1024, 2),
        "disk_used_gb": round(disk.used / 1024 / 1024 / 1024, 2),
        "disk_free_gb": round(disk.free / 1024 / 1024 / 1024, 2),
    }


@app.post("/echo")
def echo(payload: EchoRequest):
    return payload