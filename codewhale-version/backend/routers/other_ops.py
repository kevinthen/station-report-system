from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from sqlalchemy import desc
from typing import List, Optional
from datetime import date

from database import get_db
from models import OtherOp, Station
from schemas import OtherOpsCreate, OtherOpsResponse
from auth import get_current_user, require_manager
from models import User

router = APIRouter(prefix="/api/other-ops", tags=["other_ops"])


def _add_station_name(db: Session, items: list) -> list:
    result = []
    for item in items:
        d = OtherOpsResponse.model_validate(item).model_dump()
        station = db.query(Station).filter(Station.id == item.station_id).first()
        d["station_name"] = station.name if station else ""
        result.append(d)
    return result


@router.get("", response_model=List[OtherOpsResponse])
def list_other_ops(
    station_id: Optional[int] = Query(None),
    start_date: Optional[date] = Query(None),
    end_date: Optional[date] = Query(None),
    category: Optional[str] = Query(None),
    db: Session = Depends(get_db),
    user: User = Depends(get_current_user),
):
    query = db.query(OtherOp)
    if user.role == "manager" and user.station_id:
        query = query.filter(OtherOp.station_id == user.station_id)
    if station_id and user.role == "admin":
        query = query.filter(OtherOp.station_id == station_id)
    if start_date:
        query = query.filter(OtherOp.record_date >= start_date)
    if end_date:
        query = query.filter(OtherOp.record_date <= end_date)
    if category:
        query = query.filter(OtherOp.category == category)
    items = query.order_by(desc(OtherOp.record_date)).limit(200).all()
    return _add_station_name(db, items)


@router.post("", response_model=OtherOpsResponse)
def create_other_ops(req: OtherOpsCreate, db: Session = Depends(get_db), user: User = Depends(require_manager)):
    if user.role == "manager" and user.station_id:
        req.station_id = user.station_id
    elif user.role == "admin" and req.station_id is None:
        raise HTTPException(status_code=400, detail="管理员请选择油站")
    elif req.station_id is None:
        raise HTTPException(status_code=400, detail="请选择油站")
    op = OtherOp(**req.model_dump(), reporter_id=user.id)
    db.add(op)
    db.commit()
    db.refresh(op)
    return _add_station_name(db, [op])[0]
