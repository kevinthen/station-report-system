from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List

from database import get_db
from models import Station
from schemas import StationCreate, StationResponse
from auth import require_admin

router = APIRouter(prefix="/api/stations", tags=["stations"])


@router.get("", response_model=List[StationResponse])
def list_stations(db: Session = Depends(get_db)):
    return db.query(Station).order_by(Station.id).all()


@router.post("", response_model=StationResponse)
def create_station(req: StationCreate, db: Session = Depends(get_db), _=Depends(require_admin)):
    existing = db.query(Station).filter(Station.name == req.name).first()
    if existing:
        raise HTTPException(status_code=400, detail="油站已存在")
    station = Station(name=req.name, full_name=req.full_name)
    db.add(station)
    db.commit()
    db.refresh(station)
    return station


@router.delete("/{station_id}")
def delete_station(station_id: int, db: Session = Depends(get_db), _=Depends(require_admin)):
    station = db.query(Station).filter(Station.id == station_id).first()
    if not station:
        raise HTTPException(status_code=404, detail="油站不存在")
    db.delete(station)
    db.commit()
    return {"message": "已删除"}
