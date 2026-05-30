import os
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from database import SessionLocal, engine, Base
from models import User, Station
from auth import hash_password


def seed_initial_data():
    """Seed default admin account and 10 stations."""
    db = SessionLocal()
    try:
        # Check if admin exists
        admin = db.query(User).filter(User.username == "admin").first()
        if admin:
            return  # Already seeded

        # Create 10 default stations
        stations_data = [
            ("QK", "QK加油站"),
            ("ZSL", "ZSL加油站"),
            ("HS", "HS加油站"),
            ("BL", "BL加油站"),
            ("CJ", "CJ加油站"),
            ("XH", "XH加油站"),
            ("DT", "DT加油站"),
            ("JY", "JY加油站"),
            ("XF", "XF加油站"),
            ("YD", "YD加油站"),
        ]

        for name, full_name in stations_data:
            station = Station(name=name, full_name=full_name)
            db.add(station)
        db.flush()

        # Create admin user
        admin_password = os.getenv("ADMIN_PASSWORD", "admin123")
        admin_user = User(
            username="admin",
            password_hash=hash_password(admin_password),
            role="admin",
            display_name="系统管理员",
        )
        db.add(admin_user)

        db.commit()
        print("✅ 初始数据已创建：管理员 admin / 10 个油站")
    except Exception as e:
        db.rollback()
        print(f"⚠️ 种子数据初始化失败: {e}")
    finally:
        db.close()
