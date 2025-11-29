from sqlmodel import Session, select
from .models import Room
from typing import Optional

def get_room_by_room_id(session: Session, room_id: str) -> Optional[Room]:
    statement = select(Room).where(Room.room_id == room_id)
    return session.exec(statement).first()

def create_room(session: Session, room: Room) -> Room:
    session.add(room)
    session.commit()
    session.refresh(room)
    return room

def update_room_code(session: Session, room: Room, code: str) -> Room:
    room.latest_code = code
    from datetime import datetime
    room.updated_at = datetime.utcnow()
    session.add(room)
    session.commit()
    session.refresh(room)
    return room
