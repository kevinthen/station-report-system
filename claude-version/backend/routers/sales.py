from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from sqlalchemy import desc
from typing import List, Optional
from datetime import date
from database import get_db
from models import DailySale, User, Station
from schemas import DailySaleCreate, DailySaleResponse
from auth import get_current_user

router = APIRouter(prefix="/api/sales", tags=["销量日报"])


@router.get("", response_model=List[DailySaleResponse])
def list_sales(
    report_date: Optional[date] = Query(None),
    start_date: Optional[date] = Query(None),
    end_date: Optional[date] = Query(None),
    station_id: Optional[int] = Query(None),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    query = db.query(DailySale)
    if current_user.role == "manager" and current_user.station_id:
        query = query.filter(DailySale.station_id == current_user.station_id)
    if station_id and current_user.role == "admin":
        query = query.filter(DailySale.station_id == station_id)
    if report_date:
        query = query.filter(DailySale.report_date == report_date)
    if start_date:
        query = query.filter(DailySale.report_date >= start_date)
    if end_date:
        query = query.filter(DailySale.report_date <= end_date)
    results = query.order_by(desc(DailySale.report_date), DailySale.id.desc()).all()
    # Enrich with station name
    stations_map = {s.id: s.name for s in db.query(Station).all()}
    enriched = []
    for r in results:
        r_dict = {c.name: getattr(r, c.name) for c in r.__table__.columns}
        r_dict["station_name"] = stations_map.get(r.station_id)
        enriched.append(DailySaleResponse(**r_dict))
    return enriched


@router.post("", response_model=DailySaleResponse)
def create_sale(
    req: DailySaleCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    station_id = current_user.station_id
    if current_user.role != "manager" or not station_id:
        raise HTTPException(status_code=403, detail="仅站长可填报")
    sale = DailySale(
        station_id=station_id,
        report_date=req.report_date,
        product_92_volume=req.product_92_volume,
        product_92_amount=req.product_92_amount,
        product_95_volume=req.product_95_volume,
        product_95_amount=req.product_95_amount,
        product_98_volume=req.product_98_volume,
        product_98_amount=req.product_98_amount,
        diesel_volume=req.diesel_volume,
        diesel_amount=req.diesel_amount,
        notes=req.notes,
        reporter_id=current_user.id,
    )
    db.add(sale)
    db.commit()
    db.refresh(sale)
    stations_map = {s.id: s.name for s in db.query(Station).all()}
    r_dict = {c.name: getattr(sale, c.name) for c in sale.__table__.columns}
    r_dict["station_name"] = stations_map.get(sale.station_id)
    return DailySaleResponse(**r_dict)
