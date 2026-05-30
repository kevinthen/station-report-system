from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from sqlalchemy import desc
from typing import List, Optional
from datetime import date
from database import get_db
from models import Price, User, Station
from schemas import PriceCreate, PriceResponse
from auth import get_current_user

router = APIRouter(prefix="/api/prices", tags=["价格信息"])


@router.get("", response_model=List[PriceResponse])
def list_prices(
    effective_date: Optional[date] = Query(None),
    start_date: Optional[date] = Query(None),
    end_date: Optional[date] = Query(None),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    query = db.query(Price)
    if current_user.role == "manager" and current_user.station_id:
        query = query.filter(Price.station_id == current_user.station_id)
    if effective_date:
        query = query.filter(Price.effective_date == effective_date)
    if start_date:
        query = query.filter(Price.effective_date >= start_date)
    if end_date:
        query = query.filter(Price.effective_date <= end_date)
    results = query.order_by(desc(Price.effective_date), Price.id.desc()).all()
    stations_map = {s.id: s.name for s in db.query(Station).all()}
    enriched = []
    for r in results:
        r_dict = {c.name: getattr(r, c.name) for c in r.__table__.columns}
        r_dict["station_name"] = stations_map.get(r.station_id)
        enriched.append(PriceResponse(**r_dict))
    return enriched


@router.post("", response_model=PriceResponse)
def create_price(
    req: PriceCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    station_id = current_user.station_id
    if current_user.role != "manager" or not station_id:
        raise HTTPException(status_code=403, detail="仅站长可填报")
    record = Price(
        station_id=station_id,
        effective_date=req.effective_date,
        product_92_price=req.product_92_price,
        product_92_promo=req.product_92_promo,
        product_95_price=req.product_95_price,
        product_95_promo=req.product_95_promo,
        product_98_price=req.product_98_price,
        product_98_promo=req.product_98_promo,
        diesel_price=req.diesel_price,
        diesel_promo=req.diesel_promo,
        reporter_id=current_user.id,
    )
    db.add(record)
    db.commit()
    db.refresh(record)
    stations_map = {s.id: s.name for s in db.query(Station).all()}
    r_dict = {c.name: getattr(record, c.name) for c in record.__table__.columns}
    r_dict["station_name"] = stations_map.get(record.station_id)
    return PriceResponse(**r_dict)
