from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from sqlalchemy import desc
from typing import List, Optional
from datetime import date

from database import get_db
from models import Repair, Station
from schemas import RepairCreate, RepairResponse
from auth import get_current_user, require_manager
from models import User

router = APIRouter(prefix="/api/repairs", tags=["repairs"])


def _add_station_name(db: Session, items: list) -> list:
    result = []
    for item in items:
        d = RepairResponse.model_validate(item).model_dump()
        station = db.query(Station).filter(Station.id == item.station_id).first()
        d["station_name"] = station.name if station else ""
        result.append(d)
    return result


@router.get("", response_model=List[RepairResponse])
def list_repairs(
    station_id: Optional[int] = Query(None),
    start_date: Optional[date] = Query(None),
    end_date: Optional[date] = Query(None),
    status: Optional[str] = Query(None),
    db: Session = Depends(get_db),
    user: User = Depends(get_current_user),
):
    query = db.query(Repair)
    if user.role == "manager" and user.station_id:
        query = query.filter(Repair.station_id == user.station_id)
    if station_id and user.role == "admin":
        query = query.filter(Repair.station_id == station_id)
    if start_date:
        query = query.filter(Repair.report_date >= start_date)
    if end_date:
        query = query.filter(Repair.report_date <= end_date)
    if status:
        query = query.filter(Repair.status == status)
    items = query.order_by(desc(Repair.report_date)).limit(200).all()
    return _add_station_name(db, items)


@router.post("", response_model=RepairResponse)
def create_repair(req: RepairCreate, db: Session = Depends(get_db), user: User = Depends(require_manager)):
    if user.role == "manager" and user.station_id:
        req.station_id = user.station_id
    elif user.role == "admin" and req.station_id is None:
        raise HTTPException(status_code=400, detail="管理员请选择油站")
    elif req.station_id is None:
        raise HTTPException(status_code=400, detail="请选择油站")
    repair = Repair(**req.model_dump(), reporter_id=user.id)
    db.add(repair)
    db.commit()
    db.refresh(repair)
    return _add_station_name(db, [repair])[0]
