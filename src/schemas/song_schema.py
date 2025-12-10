from pydantic import BaseModel, ConfigDict

class SongBase(BaseModel):
    title: str
    artist: str

class SongCreate(SongBase):
    pass

class SongUpdate(SongBase):
    pass

class SongResponse(SongBase):
    id: int
    model_config = ConfigDict(from_attributes=True)