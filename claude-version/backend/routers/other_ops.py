from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from sqlalchemy import desc
from typing import List, Optional
from datetime import date
from database import get_db
from models import OtherOp, User, Station
from schemas import OtherOpsCreate, OtherOpsResponse
from auth import get_current_user

router = APIRouter(prefix="/api/other-ops", tags=["其他运营数据"])


@router.get("", response_model=List[OtherOpsResponse])
def list_other_ops(
    record_date: Optional[date] = Query(None),
    start_date: Optional[date] = Query(None),
    end_date: Optional[date] = Query(None),
    category: Optional[str] = Query(None),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    query = db.query(OtherOp)
    if current_user.role == "manager" and current_user.station_id:
        query = query.filter(OtherOp.station_id == current_user.station_id)
    if record_date:
        query = query.filter(OtherOp.record_date == record_date)
    if start_date:
        query = query.filter(OtherOp.record_date >= start_date)
    if end_date:
        query = query.filter(OtherOp.record_date <= end_date)
    if category:
        query = query.filter(OtherOp.category == category)
    results = query.order_by(desc(OtherOp.record_date), OtherOp.id.desc()).all()
    stations_map = {s.id: s.name for s in db.query(Station).all()}
    enriched = []
    for r in results:
        r_dict = {c.name: getattr(r, c.name) for c in r.__table__.columns}
        r_dict["station_name"] = stations_map.get(r.station_id)
        enriched.append(OtherOpsResponse(**r_dict))
    return enriched


@router.post("", response_model=OtherOpsResponse)
def create_other_ops(
    req: OtherOpsCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    station_id = current_user.station_id
    if current_user.role != "manager" or not station_id:
        raise HTTPException(status_code=403, detail="仅站长可填报")
    record = OtherOp(
        station_id=station_id,
        record_date=req.record_date,
        category=req.category,
        item_name=req.item_name,
        amount=req.amount,
        quantity=req.quantity,
        notes=req.notes,
        reporter_id=current_user.id,
    )
    db.add(record)
    db.commit()
    db.refresh(record)
    stations_map = {s.id: s.name for s in db.query(Station).all()}
    r_dict = {c.name: getattr(record, c.name) for c in record.__table__.columns}
    r_dict["station_name"] = stations_map.get(record.station_id)
    return OtherOpsResponse(**r_dict)
