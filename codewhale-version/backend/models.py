import datetime
from sqlalchemy import Column, Integer, String, Float, Date, DateTime, Text, ForeignKey
from sqlalchemy.orm import relationship
from database import Base


class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    username = Column(String(50), unique=True, nullable=False, index=True)
    password_hash = Column(String(255), nullable=False)
    role = Column(String(20), nullable=False)  # admin or manager
    station_id = Column(Integer, ForeignKey("stations.id"), nullable=True)
    display_name = Column(String(100), nullable=True)
    created_at = Column(DateTime, default=datetime.datetime.utcnow)

    station = relationship("Station", backref="users")


class Station(Base):
    __tablename__ = "stations"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(20), unique=True, nullable=False)
    full_name = Column(String(100), nullable=True)
    created_at = Column(DateTime, default=datetime.datetime.utcnow)


class DailySale(Base):
    __tablename__ = "daily_sales"

    id = Column(Integer, primary_key=True, index=True)
    station_id = Column(Integer, ForeignKey("stations.id"), nullable=False)
    report_date = Column(Date, nullable=False, index=True)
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

    station = relationship("Station")
    reporter = relationship("User")


class Inventory(Base):
    __tablename__ = "inventory"

    id = Column(Integer, primary_key=True, index=True)
    station_id = Column(Integer, ForeignKey("stations.id"), nullable=False)
    record_date = Column(Date, nullable=False, index=True)
    tank_no = Column(String(50), nullable=True)
    product_type = Column(String(20), nullable=True)
    tank_level = Column(Float, default=0)
    stock_volume = Column(Float, default=0)
    temperature = Column(Float, nullable=True)
    notes = Column(Text, nullable=True)
    reporter_id = Column(Integer, ForeignKey("users.id"), nullable=True)
    created_at = Column(DateTime, default=datetime.datetime.utcnow)

    station = relationship("Station")
    reporter = relationship("User")


class Price(Base):
    __tablename__ = "prices"

    id = Column(Integer, primary_key=True, index=True)
    station_id = Column(Integer, ForeignKey("stations.id"), nullable=False)
    effective_date = Column(Date, nullable=False, index=True)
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

    station = relationship("Station")
    reporter = relationship("User")


class Attendance(Base):
    __tablename__ = "attendance"

    id = Column(Integer, primary_key=True, index=True)
    station_id = Column(Integer, ForeignKey("stations.id"), nullable=False)
    record_date = Column(Date, nullable=False, index=True)
    staff_name = Column(String(50), nullable=False)
    shift = Column(String(20), nullable=True)
    status = Column(String(20), nullable=True)
    notes = Column(Text, nullable=True)
    reporter_id = Column(Integer, ForeignKey("users.id"), nullable=True)
    created_at = Column(DateTime, default=datetime.datetime.utcnow)

    station = relationship("Station")
    reporter = relationship("User")


class Repair(Base):
    __tablename__ = "repairs"

    id = Column(Integer, primary_key=True, index=True)
    station_id = Column(Integer, ForeignKey("stations.id"), nullable=False)
    report_date = Column(Date, nullable=False, index=True)
    equipment = Column(String(100), nullable=False)
    issue_description = Column(Text, nullable=True)
    severity = Column(String(20), default="普通")
    status = Column(String(20), default="待处理")
    resolution = Column(Text, nullable=True)
    reporter_id = Column(Integer, ForeignKey("users.id"), nullable=True)
    created_at = Column(DateTime, default=datetime.datetime.utcnow)

    station = relationship("Station")
    reporter = relationship("User")


class OtherOp(Base):
    __tablename__ = "other_ops"

    id = Column(Integer, primary_key=True, index=True)
    station_id = Column(Integer, ForeignKey("stations.id"), nullable=False)
    record_date = Column(Date, nullable=False, index=True)
    category = Column(String(50), nullable=True)
    item_name = Column(String(100), nullable=True)
    amount = Column(Float, default=0)
    quantity = Column(Integer, default=0)
    notes = Column(Text, nullable=True)
    reporter_id = Column(Integer, ForeignKey("users.id"), nullable=True)
    created_at = Column(DateTime, default=datetime.datetime.utcnow)

    station = relationship("Station")
    reporter = relationship("User")
