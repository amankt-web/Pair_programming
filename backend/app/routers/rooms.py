from fastapi import APIRouter, HTTPException
from sqlmodel import Session
from ..schemas import CreateRoomResponse
from ..models import Room
from ..crud import create_room, get_room_by_room_id
from fastapi import status
from sqlmodel import create_engine
import os

router = APIRouter()
DATABASE_URL = os.environ.get("DATABASE_URL", "sqlite:///./dev.db")
engine = create_engine(DATABASE_URL, echo=False, connect_args={"check_same_thread": False} if "sqlite" in DATABASE_URL else {})

@router.post("/", response_model=CreateRoomResponse, status_code=status.HTTP_201_CREATED)
def create_new_room():
    r = Room()
    with Session(engine) as session:
        created = create_room(session, r)
        return {"roomId": created.room_id}

@router.get("/{room_id}")
def get_room(room_id: str):
    with Session(engine) as session:
        room = get_room_by_room_id(session, room_id)
        if not room:
            raise HTTPException(status_code=404, detail="Room not found")
        return {"roomId": room.room_id, "latest_code": room.latest_code or "", "language": room.language}
