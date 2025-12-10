from typing import Optional
from pydantic import BaseModel, ConfigDict

class SongBase(BaseModel):
    title: str
    artist: str

class SongCreate(SongBase):
    pass

class SongUpdate(BaseModel):
    title: Optional[str] = None
    artist: Optional[str] = None

class SongResponse(SongBase):
    id: int
    model_config = ConfigDict(from_attributes=True)