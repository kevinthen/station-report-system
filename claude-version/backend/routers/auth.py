from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from database import get_db
from models import User, Station
from schemas import LoginRequest, TokenResponse, UserInfo
from auth import verify_password, create_access_token, get_current_user

router = APIRouter(prefix="/api/auth", tags=["认证"])


@router.post("/login", response_model=TokenResponse)
def login(req: LoginRequest, db: Session = Depends(get_db)):
    user = db.query(User).filter(User.username == req.username).first()
    if not user or not verify_password(req.password, user.password_hash):
        raise HTTPException(status_code=401, detail="用户名或密码错误")
    token = create_access_token(data={"sub": str(user.id)})
    return TokenResponse(access_token=token)


@router.get("/me", response_model=UserInfo)
def get_me(current_user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    station_name = None
    if current_user.station_id:
        station = db.query(Station).filter(Station.id == current_user.station_id).first()
        if station:
            station_name = station.name
    return UserInfo(
        id=current_user.id,
        username=current_user.username,
        role=current_user.role,
        station_id=current_user.station_id,
        display_name=current_user.display_name,
        station_name=station_name,
    )
