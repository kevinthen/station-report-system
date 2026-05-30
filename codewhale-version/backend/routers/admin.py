from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from sqlalchemy import func, desc
from typing import List

from database import get_db
from models import Station, DailySale, Price, Repair, Attendance, User
from schemas import OverviewItem, DailySaleResponse, PriceResponse
from auth import require_admin
from datetime import date

router = APIRouter(prefix="/api/admin", tags=["admin"])


def _to_sale_response(sale) -> dict:
    if not sale:
        return None
    d = DailySaleResponse.model_validate(sale).model_dump()
    d["station_name"] = sale.station.name if sale.station else ""
    return d


def _to_price_response(price) -> dict:
    if not price:
        return None
    d = PriceResponse.model_validate(price).model_dump()
    d["station_name"] = price.station.name if price.station else ""
    return d


@router.get("/overview", response_model=List[OverviewItem])
def get_overview(db: Session = Depends(get_db), _=Depends(require_admin)):
    stations = db.query(Station).order_by(Station.id).all()
    today = date.today()
    result = []

    for st in stations:
        latest_sale = (
            db.query(DailySale)
            .filter(DailySale.station_id == st.id)
            .order_by(desc(DailySale.report_date))
            .first()
        )
        latest_price = (
            db.query(Price)
            .filter(Price.station_id == st.id)
            .order_by(desc(Price.effective_date))
            .first()
        )
        pending_repairs = (
            db.query(Repair)
            .filter(Repair.station_id == st.id, Repair.status == "待处理")
            .count()
        )
        today_attendance = (
            db.query(Attendance)
            .filter(Attendance.station_id == st.id, Attendance.record_date == today)
            .count()
        )

        result.append(
            OverviewItem(
                station_name=st.name,
                latest_sales=_to_sale_response(latest_sale),
                latest_prices=_to_price_response(latest_price),
                pending_repairs=pending_repairs,
                today_attendance_count=today_attendance,
            )
        )
    return result
