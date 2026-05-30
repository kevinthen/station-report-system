import os
import sys
import logging
from pathlib import Path
from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from fastapi.middleware.cors import CORSMiddleware

# Ensure backend directory is in path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from database import engine, Base
from models import User, Station, DailySale, Inventory, Price, Attendance, Repair, OtherOp

# Create tables
Base.metadata.create_all(bind=engine)

# Import routers
from routers import auth, stations, users, sales, inventory, prices, attendance, repairs, other_ops, admin

# Setup logging
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s",
    handlers=[
        logging.FileHandler("station_system.log", encoding="utf-8"),
        logging.StreamHandler(),
    ],
)

app = FastAPI(title="加油站信息采集系统", version="1.0.0")

# CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Mount API routers
app.include_router(auth.router)
app.include_router(stations.router)
app.include_router(users.router)
app.include_router(sales.router)
app.include_router(inventory.router)
app.include_router(prices.router)
app.include_router(attendance.router)
app.include_router(repairs.router)
app.include_router(other_ops.router)
app.include_router(admin.router)

# Serve static files (frontend build)
from fastapi.responses import FileResponse

static_dir = Path(__file__).parent / "static"


@app.get("/{full_path:path}")
async def serve_spa(full_path: str):
    """Serve SPA - return index.html for all non-API and non-health routes."""
    if full_path.startswith("api/"):
        return {"detail": "Not Found"}
    file_path = static_dir / full_path
    if file_path.exists() and file_path.is_file():
        return FileResponse(str(file_path))
    index = static_dir / "index.html"
    if index.exists():
        return FileResponse(str(index))
    return {"detail": "Not Found"}


@app.on_event("startup")
def startup():
    logging.info("加油站信息采集系统启动")


@app.get("/api/health")
def health():
    return {"status": "ok"}
