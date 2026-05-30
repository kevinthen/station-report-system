from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from database import get_db
from models import Station, User
from schemas import StationCreate, StationResponse
from auth import get_current_user

router = APIRouter(prefix="/api/stations", tags=["油站管理"])


@router.get("", response_model=List[StationResponse])
def list_stations(db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    return db.query(Station).order_by(Station.id).all()


@router.post("", response_model=StationResponse)
def create_station(
    req: StationCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    if current_user.role != "admin":
        raise HTTPException(status_code=403, detail="仅管理员可操作")
    existing = db.query(Station).filter(Station.name == req.name).first()
    if existing:
        raise HTTPException(status_code=400, detail="油站已存在")
    station = Station(name=req.name, full_name=req.full_name)
    db.add(station)
    db.commit()
    db.refresh(station)
    return station


@router.delete("/{station_id}", response_model=dict)
def delete_station(
    station_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    if current_user.role != "admin":
        raise HTTPException(status_code=403, detail="仅管理员可操作")
    station = db.query(Station).filter(Station.id == station_id).first()
    if not station:
        raise HTTPException(status_code=404, detail="油站不存在")
    # Unlink users
    db.query(User).filter(User.station_id == station_id).update({User.station_id: None})
    db.delete(station)
    db.commit()
    return {"message": "已删除"}
