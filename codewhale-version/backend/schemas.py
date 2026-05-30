from pydantic import BaseModel
from typing import Optional, List
from datetime import date, datetime


# --- Auth ---
class LoginRequest(BaseModel):
    username: str
    password: str


class TokenResponse(BaseModel):
    access_token: str
    token_type: str = "bearer"


class UserInfo(BaseModel):
    id: int
    username: str
    role: str
    station_id: Optional[int] = None
    display_name: Optional[str] = None
    station_name: Optional[str] = None

    class Config:
        from_attributes = True


# --- Station ---
class StationCreate(BaseModel):
    name: str
    full_name: Optional[str] = None


class StationResponse(BaseModel):
    id: int
    name: str
    full_name: Optional[str] = None
    created_at: Optional[datetime] = None

    class Config:
        from_attributes = True


# --- User Management ---
class UserCreate(BaseModel):
    username: str
    password: str
    role: str = "manager"
    station_id: Optional[int] = None
    display_name: Optional[str] = None


class UserResponse(BaseModel):
    id: int
    username: str
    role: str
    station_id: Optional[int] = None
    display_name: Optional[str] = None
    created_at: Optional[datetime] = None

    class Config:
        from_attributes = True


# --- Daily Sales ---
class DailySaleCreate(BaseModel):
    station_id: Optional[int] = None
    report_date: date
    product_92_volume: float = 0
    product_92_amount: float = 0
    product_95_volume: float = 0
    product_95_amount: float = 0
    product_98_volume: float = 0
    product_98_amount: float = 0
    diesel_volume: float = 0
    diesel_amount: float = 0
    notes: Optional[str] = None


class DailySaleResponse(DailySaleCreate):
    id: int
    reporter_id: Optional[int] = None
    created_at: Optional[datetime] = None
    station_name: Optional[str] = None

    class Config:
        from_attributes = True


# --- Inventory ---
class InventoryCreate(BaseModel):
    station_id: Optional[int] = None
    record_date: date
    tank_no: Optional[str] = None
    product_type: Optional[str] = None
    tank_level: float = 0
    stock_volume: float = 0
    temperature: Optional[float] = None
    notes: Optional[str] = None


class InventoryResponse(InventoryCreate):
    id: int
    reporter_id: Optional[int] = None
    created_at: Optional[datetime] = None
    station_name: Optional[str] = None

    class Config:
        from_attributes = True


# --- Price ---
class PriceCreate(BaseModel):
    station_id: Optional[int] = None
    effective_date: date
    product_92_price: float = 0
    product_92_promo: Optional[float] = None
    product_95_price: float = 0
    product_95_promo: Optional[float] = None
    product_98_price: float = 0
    product_98_promo: Optional[float] = None
    diesel_price: float = 0
    diesel_promo: Optional[float] = None


class PriceResponse(PriceCreate):
    id: int
    reporter_id: Optional[int] = None
    created_at: Optional[datetime] = None
    station_name: Optional[str] = None

    class Config:
        from_attributes = True


# --- Attendance ---
class AttendanceCreate(BaseModel):
    station_id: Optional[int] = None
    record_date: date
    staff_name: str
    shift: Optional[str] = None
    status: Optional[str] = None
    notes: Optional[str] = None


class AttendanceResponse(AttendanceCreate):
    id: int
    reporter_id: Optional[int] = None
    created_at: Optional[datetime] = None
    station_name: Optional[str] = None

    class Config:
        from_attributes = True


# --- Repair ---
class RepairCreate(BaseModel):
    station_id: Optional[int] = None
    report_date: date
    equipment: str
    issue_description: Optional[str] = None
    severity: str = "普通"
    status: str = "待处理"
    resolution: Optional[str] = None


class RepairResponse(RepairCreate):
    id: int
    reporter_id: Optional[int] = None
    created_at: Optional[datetime] = None
    station_name: Optional[str] = None

    class Config:
        from_attributes = True


# --- Other Ops ---
class OtherOpsCreate(BaseModel):
    station_id: Optional[int] = None
    record_date: date
    category: Optional[str] = None
    item_name: Optional[str] = None
    amount: float = 0
    quantity: int = 0
    notes: Optional[str] = None


class OtherOpsResponse(OtherOpsCreate):
    id: int
    reporter_id: Optional[int] = None
    created_at: Optional[datetime] = None
    station_name: Optional[str] = None

    class Config:
        from_attributes = True


# --- Admin Overview ---
class OverviewItem(BaseModel):
    station_name: str
    latest_sales: Optional[DailySaleResponse] = None
    latest_prices: Optional[PriceResponse] = None
    pending_repairs: int = 0
    today_attendance_count: int = 0
