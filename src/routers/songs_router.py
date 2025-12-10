from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from sqlalchemy.orm import Session

from src.database.db import get_db
from src.models import song
from src.models.song import Song
from src.schemas.song_schema import SongCreate, SongResponse, SongUpdate
from src.services import song_service
from src.services.song_service import SongService

router = APIRouter(prefix="/songs", tags=["Songs"])


def set_song_service(db:Session = Depends(get_db))->SongService:
    return SongService(db)

@router.post("/", response_model=SongCreate, status_code=201)
async def create_song(song_data: SongCreate, song_service: SongService = Depends(set_song_service)):
    print(song_data)
    return await song_service.create_song(song_data)

@router.get("/", response_model=list[SongResponse], status_code=200)
async def get_all_songs(song_service: SongService = Depends(set_song_service)):
    return await song_service.get_all()


@router.patch("/{song_id}", response_model=SongResponse)
async def update_song(song_id:int, song_update:SongUpdate, session: AsyncSession = Depends(get_db)):
    if await session.get(Song, song_id) is None:
        raise HTTPException(status_code=404, detail="Song not found")
    session.refresh(song)
    return