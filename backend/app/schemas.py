from pydantic import BaseModel
from typing import Optional

class CreateRoomResponse(BaseModel):
    roomId: str

class AutocompleteRequest(BaseModel):
    code: str
    cursorPosition: int
    language: Optional[str] = "python"

class AutocompleteResponse(BaseModel):
    suggestion: str
