import json
from typing import Dict, Set
from fastapi import WebSocket
from sqlmodel import Session
from .models import Room

class ConnectionManager:
    def __init__(self):
        self.active: Dict[str, Set[WebSocket]] = {}
        self.code_state: Dict[str, str] = {}
        self.engine = None

    async def connect(self, room_id: str, websocket: WebSocket):
        await websocket.accept()
        conns = self.active.setdefault(room_id, set())
        conns.add(websocket)

    def disconnect(self, room_id: str, websocket: WebSocket):
        conns = self.active.get(room_id)
        if not conns:
            return
        conns.discard(websocket)
        if len(conns) == 0:
            self.active.pop(room_id, None)

    async def broadcast_to_room(self, room_id: str, message: dict, sender: WebSocket = None):
        conns = self.active.get(room_id, set()).copy()
        text = json.dumps(message)
        for ws in conns:
            if ws == sender:
                continue
            try:
                await ws.send_text(text)
            except Exception:
                pass

    async def get_or_load_code(self, room_id: str) -> str:
        if room_id in self.code_state:
            return self.code_state[room_id]
        if self.engine:
            with Session(self.engine) as session:
                room = session.query(Room).filter(Room.room_id == room_id).first()
                if room:
                    self.code_state[room_id] = room.latest_code or ""
                    return self.code_state[room_id]
        self.code_state[room_id] = ""
        return ""

    async def save_code_to_db(self, room_id: str, code: str):
        if not self.engine:
            return
        with Session(self.engine) as session:
            room = session.query(Room).filter(Room.room_id == room_id).first()
            if room:
                room.latest_code = code
                from datetime import datetime
                room.updated_at = datetime.utcnow()
                session.add(room)
                session.commit()
            else:
                r = Room(room_id=room_id, latest_code=code)
                session.add(r)
                session.commit()

manager = ConnectionManager()
