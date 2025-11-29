from sqlmodel import SQLModel, Field
from typing import Optional
from datetime import datetime
import uuid

class Room(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    room_id: str = Field(index=True, default_factory=lambda: str(uuid.uuid4()))
    latest_code: Optional[str] = Field(default="")
    language: Optional[str] = Field(default="python")
    updated_at: datetime = Field(default_factory=datetime.utcnow)
