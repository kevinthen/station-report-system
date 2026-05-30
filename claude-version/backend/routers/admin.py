from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from sqlalchemy import desc, func
from typing import List
from database import get_db
from models import User, Station, DailySale, Inventory, Price, Repair
from schemas import StationOverview
from auth import get_current_user

router = APIRouter(prefix="/api/admin", tags=["管理员概览"])


@router.get("/overview", response_model=List[StationOverview])
def get_overview(db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    if current_user.role != "admin":
        raise HTTPException(status_code=403, detail="仅管理员可查看")
    stations = db.query(Station).order_by(Station.id).all()
    result = []

    for station in stations:
        # Latest sales
        latest_sale = (
            db.query(DailySale)
            .filter(DailySale.station_id == station.id)
            .order_by(desc(DailySale.report_date))
            .first()
        )
        # Latest inventory
        latest_inv = (
            db.query(Inventory)
            .filter(Inventory.station_id == station.id)
            .order_by(desc(Inventory.record_date))
            .first()
        )
        # Latest prices
        latest_price = (
            db.query(Price)
            .filter(Price.station_id == station.id)
            .order_by(desc(Price.effective_date))
            .first()
        )
        # Pending repairs count
        pending_count = (
            db.query(func.count(Repair.id))
            .filter(Repair.station_id == station.id, Repair.status.in_(["待处理", "处理中"]))
            .scalar()
        ) or 0

        def model_to_dict(m):
            if not m:
                return None
            return {c.name: getattr(m, c.name) for c in m.__table__.columns}

        result.append(
            StationOverview(
                station_name=station.name,
                latest_sales=model_to_dict(latest_sale),
                latest_inventory=model_to_dict(latest_inv),
                latest_prices=model_to_dict(latest_price),
                pending_repairs=pending_count,
            )
        )

    return result
