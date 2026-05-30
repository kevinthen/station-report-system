import os
import sys
import logging
from pathlib import Path
from dotenv import load_dotenv

# Load .env from project root
env_path = Path(__file__).resolve().parent.parent / ".env"
load_dotenv(dotenv_path=env_path)

# Add backend dir to sys.path
sys.path.insert(0, str(Path(__file__).resolve().parent))

from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from fastapi.middleware.cors import CORSMiddleware

from database import engine, Base
from seed import seed_initial_data

# Create tables
Base.metadata.create_all(bind=engine)

# Seed initial data
seed_initial_data()

app = FastAPI(title="加油站信息采集系统", version="1.0.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Import and include routers
from routers.auth import router as auth_router
from routers.stations import router as stations_router
from routers.users import router as users_router
from routers.sales import router as sales_router
from routers.inventory import router as inventory_router
from routers.prices import router as prices_router
from routers.attendance import router as attendance_router
from routers.repairs import router as repairs_router
from routers.other_ops import router as other_ops_router
from routers.admin import router as admin_router

app.include_router(auth_router)
app.include_router(stations_router)
app.include_router(users_router)
app.include_router(sales_router)
app.include_router(inventory_router)
app.include_router(prices_router)
app.include_router(attendance_router)
app.include_router(repairs_router)
app.include_router(other_ops_router)
app.include_router(admin_router)

# Mount frontend static files
static_dir = Path(__file__).resolve().parent / "static"
if static_dir.exists():
    app.mount("/", StaticFiles(directory=str(static_dir), html=True), name="static")

# Logging
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    handlers=[
        logging.FileHandler("station_report.log", encoding="utf-8"),
        logging.StreamHandler(),
    ],
)


if __name__ == "__main__":
    import uvicorn
    port = int(os.getenv("PORT", "8001"))
    uvicorn.run("main:app", host="0.0.0.0", port=port, reload=True)
