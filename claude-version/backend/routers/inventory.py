from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from sqlalchemy import desc
from typing import List, Optional
from datetime import date
from database import get_db
from models import Inventory, User, Station
from schemas import InventoryCreate, InventoryResponse
from auth import get_current_user

router = APIRouter(prefix="/api/inventory", tags=["库存管理"])


@router.get("", response_model=List[InventoryResponse])
def list_inventory(
    record_date: Optional[date] = Query(None),
    start_date: Optional[date] = Query(None),
    end_date: Optional[date] = Query(None),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    query = db.query(Inventory)
    if current_user.role == "manager" and current_user.station_id:
        query = query.filter(Inventory.station_id == current_user.station_id)
    if record_date:
        query = query.filter(Inventory.record_date == record_date)
    if start_date:
        query = query.filter(Inventory.record_date >= start_date)
    if end_date:
        query = query.filter(Inventory.record_date <= end_date)
    results = query.order_by(desc(Inventory.record_date), Inventory.id.desc()).all()
    stations_map = {s.id: s.name for s in db.query(Station).all()}
    enriched = []
    for r in results:
        r_dict = {c.name: getattr(r, c.name) for c in r.__table__.columns}
        r_dict["station_name"] = stations_map.get(r.station_id)
        enriched.append(InventoryResponse(**r_dict))
    return enriched


@router.post("", response_model=InventoryResponse)
def create_inventory(
    req: InventoryCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    station_id = current_user.station_id
    if current_user.role != "manager" or not station_id:
        raise HTTPException(status_code=403, detail="仅站长可填报")
    record = Inventory(
        station_id=station_id,
        record_date=req.record_date,
        tank_no=req.tank_no,
        product_type=req.product_type,
        tank_level=req.tank_level,
        stock_volume=req.stock_volume,
        temperature=req.temperature,
        notes=req.notes,
        reporter_id=current_user.id,
    )
    db.add(record)
    db.commit()
    db.refresh(record)
    stations_map = {s.id: s.name for s in db.query(Station).all()}
    r_dict = {c.name: getattr(record, c.name) for c in record.__table__.columns}
    r_dict["station_name"] = stations_map.get(record.station_id)
    return InventoryResponse(**r_dict)
