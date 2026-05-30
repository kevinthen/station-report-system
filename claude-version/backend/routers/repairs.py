from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from sqlalchemy import desc
from typing import List, Optional
from datetime import date
from database import get_db
from models import Repair, User, Station
from schemas import RepairCreate, RepairResponse
from auth import get_current_user

router = APIRouter(prefix="/api/repairs", tags=["设备报修"])


@router.get("", response_model=List[RepairResponse])
def list_repairs(
    report_date: Optional[date] = Query(None),
    start_date: Optional[date] = Query(None),
    end_date: Optional[date] = Query(None),
    status: Optional[str] = Query(None),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    query = db.query(Repair)
    if current_user.role == "manager" and current_user.station_id:
        query = query.filter(Repair.station_id == current_user.station_id)
    if report_date:
        query = query.filter(Repair.report_date == report_date)
    if start_date:
        query = query.filter(Repair.report_date >= start_date)
    if end_date:
        query = query.filter(Repair.report_date <= end_date)
    if status:
        query = query.filter(Repair.status == status)
    results = query.order_by(desc(Repair.report_date), Repair.id.desc()).all()
    stations_map = {s.id: s.name for s in db.query(Station).all()}
    enriched = []
    for r in results:
        r_dict = {c.name: getattr(r, c.name) for c in r.__table__.columns}
        r_dict["station_name"] = stations_map.get(r.station_id)
        enriched.append(RepairResponse(**r_dict))
    return enriched


@router.post("", response_model=RepairResponse)
def create_repair(
    req: RepairCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    station_id = current_user.station_id
    if current_user.role != "manager" or not station_id:
        raise HTTPException(status_code=403, detail="仅站长可填报")
    record = Repair(
        station_id=station_id,
        report_date=req.report_date,
        equipment=req.equipment,
        issue_description=req.issue_description,
        severity=req.severity,
        status=req.status,
        resolution=req.resolution,
        reporter_id=current_user.id,
    )
    db.add(record)
    db.commit()
    db.refresh(record)
    stations_map = {s.id: s.name for s in db.query(Station).all()}
    r_dict = {c.name: getattr(record, c.name) for c in record.__table__.columns}
    r_dict["station_name"] = stations_map.get(record.station_id)
    return RepairResponse(**r_dict)
