import datetime
from sqlalchemy import Column, Integer, String, Float, DateTime, Date, Text, ForeignKey
from database import Base


class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    username = Column(String(50), unique=True, nullable=False, index=True)
    password_hash = Column(String(255), nullable=False)
    role = Column(String(20), nullable=False)  # 'admin' or 'manager'
    station_id = Column(Integer, ForeignKey("stations.id"), nullable=True)
    display_name = Column(String(100), nullable=True)
    created_at = Column(DateTime, default=datetime.datetime.utcnow)


class Station(Base):
    __tablename__ = "stations"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    name = Column(String(50), unique=True, nullable=False)
    full_name = Column(String(200), nullable=True)
    created_at = Column(DateTime, default=datetime.datetime.utcnow)


class DailySale(Base):
    __tablename__ = "daily_sales"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    station_id = Column(Integer, ForeignKey("stations.id"), nullable=False)
    report_date = Column(Date, nullable=False)
    product_92_volume = Column(Float, default=0)
    product_92_amount = Column(Float, default=0)
    product_95_volume = Column(Float, default=0)
    product_95_amount = Column(Float, default=0)
    product_98_volume = Column(Float, default=0)
    product_98_amount = Column(Float, default=0)
    diesel_volume = Column(Float, default=0)
    diesel_amount = Column(Float, default=0)
    notes = Column(Text, nullable=True)
    reporter_id = Column(Integer, ForeignKey("users.id"), nullable=True)
    created_at = Column(DateTime, default=datetime.datetime.utcnow)


class Inventory(Base):
    __tablename__ = "inventory"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    station_id = Column(Integer, ForeignKey("stations.id"), nullable=False)
    record_date = Column(Date, nullable=False)
    tank_no = Column(String(50), nullable=False)
    product_type = Column(String(50), nullable=False)
    tank_level = Column(Float, default=0)
    stock_volume = Column(Float, default=0)
    temperature = Column(Float, default=0)
    notes = Column(Text, nullable=True)
    reporter_id = Column(Integer, ForeignKey("users.id"), nullable=True)
    created_at = Column(DateTime, default=datetime.datetime.utcnow)


class Price(Base):
    __tablename__ = "prices"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    station_id = Column(Integer, ForeignKey("stations.id"), nullable=False)
    effective_date = Column(Date, nullable=False)
    product_92_price = Column(Float, default=0)
    product_92_promo = Column(Float, nullable=True)
    product_95_price = Column(Float, default=0)
    product_95_promo = Column(Float, nullable=True)
    product_98_price = Column(Float, default=0)
    product_98_promo = Column(Float, nullable=True)
    diesel_price = Column(Float, default=0)
    diesel_promo = Column(Float, nullable=True)
    reporter_id = Column(Integer, ForeignKey("users.id"), nullable=True)
    created_at = Column(DateTime, default=datetime.datetime.utcnow)


class Attendance(Base):
    __tablename__ = "attendance"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    station_id = Column(Integer, ForeignKey("stations.id"), nullable=False)
    record_date = Column(Date, nullable=False)
    staff_name = Column(String(100), nullable=False)
    shift = Column(String(20), nullable=False)
    status = Column(String(20), nullable=False)
    notes = Column(Text, nullable=True)
    reporter_id = Column(Integer, ForeignKey("users.id"), nullable=True)
    created_at = Column(DateTime, default=datetime.datetime.utcnow)


class Repair(Base):
    __tablename__ = "repairs"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    station_id = Column(Integer, ForeignKey("stations.id"), nullable=False)
    report_date = Column(Date, nullable=False)
    equipment = Column(String(200), nullable=False)
    issue_description = Column(Text, nullable=False)
    severity = Column(String(20), nullable=False)
    status = Column(String(20), default="待处理")
    resolution = Column(Text, nullable=True)
    reporter_id = Column(Integer, ForeignKey("users.id"), nullable=True)
    created_at = Column(DateTime, default=datetime.datetime.utcnow)


class OtherOp(Base):
    __tablename__ = "other_ops"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    station_id = Column(Integer, ForeignKey("stations.id"), nullable=False)
    record_date = Column(Date, nullable=False)
    category = Column(String(50), nullable=False)
    item_name = Column(String(200), nullable=False)
    amount = Column(Float, default=0)
    quantity = Column(Integer, default=0)
    notes = Column(Text, nullable=True)
    reporter_id = Column(Integer, ForeignKey("users.id"), nullable=True)
    created_at = Column(DateTime, default=datetime.datetime.utcnow)
