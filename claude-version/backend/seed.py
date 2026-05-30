"""Seed script: create default admin user and 10 stations."""
import sys
import os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from database import engine, Base, SessionLocal
from models import User, Station
from auth import hash_password


def seed():
    Base.metadata.create_all(bind=engine)
    db = SessionLocal()

    # Create 10 default stations
    station_names = [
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

    for name, full_name in station_names:
        existing = db.query(Station).filter(Station.name == name).first()
        if not existing:
            db.add(Station(name=name, full_name=full_name))
            print(f"  ✓ Created station: {name}")

    # Create admin user
    admin = db.query(User).filter(User.username == "admin").first()
    if not admin:
        admin_pwd = os.getenv("ADMIN_PASSWORD", "admin123")
        admin = User(
            username="admin",
            password_hash=hash_password(admin_pwd),
            role="admin",
            display_name="系统管理员",
        )
        db.add(admin)
        print(f"  ✓ Created admin user (password: {admin_pwd})")
    else:
        print("  - Admin user already exists")

    db.commit()
    db.close()
    print("  ✓ Seed completed!")


if __name__ == "__main__":
    seed()
