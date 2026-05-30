from pydantic import BaseModel
from typing import Optional, List
from datetime import date, datetime


# === Auth ===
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


# === Station ===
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


# === User Management ===
class UserCreate(BaseModel):
    username: str
    password: str
    role: str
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


# === Daily Sales ===
class DailySaleCreate(BaseModel):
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

class DailySaleResponse(BaseModel):
    id: int
    station_id: int
    report_date: date
    product_92_volume: float
    product_92_amount: float
    product_95_volume: float
    product_95_amount: float
    product_98_volume: float
    product_98_amount: float
    diesel_volume: float
    diesel_amount: float
    notes: Optional[str] = None
    reporter_id: Optional[int] = None
    created_at: Optional[datetime] = None
    station_name: Optional[str] = None

    class Config:
        from_attributes = True


# === Inventory ===
class InventoryCreate(BaseModel):
    record_date: date
    tank_no: str
    product_type: str
    tank_level: float = 0
    stock_volume: float = 0
    temperature: float = 0
    notes: Optional[str] = None

class InventoryResponse(BaseModel):
    id: int
    station_id: int
    record_date: date
    tank_no: str
    product_type: str
    tank_level: float
    stock_volume: float
    temperature: float
    notes: Optional[str] = None
    reporter_id: Optional[int] = None
    created_at: Optional[datetime] = None
    station_name: Optional[str] = None

    class Config:
        from_attributes = True


# === Prices ===
class PriceCreate(BaseModel):
    effective_date: date
    product_92_price: float = 0
    product_92_promo: Optional[float] = None
    product_95_price: float = 0
    product_95_promo: Optional[float] = None
    product_98_price: float = 0
    product_98_promo: Optional[float] = None
    diesel_price: float = 0
    diesel_promo: Optional[float] = None

class PriceResponse(BaseModel):
    id: int
    station_id: int
    effective_date: date
    product_92_price: float
    product_92_promo: Optional[float] = None
    product_95_price: float
    product_95_promo: Optional[float] = None
    product_98_price: float
    product_98_promo: Optional[float] = None
    diesel_price: float
    diesel_promo: Optional[float] = None
    reporter_id: Optional[int] = None
    created_at: Optional[datetime] = None
    station_name: Optional[str] = None

    class Config:
        from_attributes = True


# === Attendance ===
class AttendanceCreate(BaseModel):
    record_date: date
    staff_name: str
    shift: str
    status: str
    notes: Optional[str] = None

class AttendanceResponse(BaseModel):
    id: int
    station_id: int
    record_date: date
    staff_name: str
    shift: str
    status: str
    notes: Optional[str] = None
    reporter_id: Optional[int] = None
    created_at: Optional[datetime] = None
    station_name: Optional[str] = None

    class Config:
        from_attributes = True


# === Repairs ===
class RepairCreate(BaseModel):
    report_date: date
    equipment: str
    issue_description: str
    severity: str = "普通"
    status: str = "待处理"
    resolution: Optional[str] = None

class RepairResponse(BaseModel):
    id: int
    station_id: int
    report_date: date
    equipment: str
    issue_description: str
    severity: str
    status: str
    resolution: Optional[str] = None
    reporter_id: Optional[int] = None
    created_at: Optional[datetime] = None
    station_name: Optional[str] = None

    class Config:
        from_attributes = True


# === OtherOps ===
class OtherOpsCreate(BaseModel):
    record_date: date
    category: str
    item_name: str
    amount: float = 0
    quantity: int = 0
    notes: Optional[str] = None

class OtherOpsResponse(BaseModel):
    id: int
    station_id: int
    record_date: date
    category: str
    item_name: str
    amount: float
    quantity: int
    notes: Optional[str] = None
    reporter_id: Optional[int] = None
    created_at: Optional[datetime] = None
    station_name: Optional[str] = None

    class Config:
        from_attributes = True


# === Overview ===
class StationOverview(BaseModel):
    station_name: str
    latest_sales: Optional[dict] = None
    latest_inventory: Optional[dict] = None
    latest_prices: Optional[dict] = None
    pending_repairs: int = 0
