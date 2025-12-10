from sqlalchemy.orm import Session
from sqlalchemy.sql import select
from src.models.song import Song
from src.schemas.song_schema import SongBase, SongCreate


class SongRepository:
    def __init__(self, db:Session):
        self.db = db

    def get_song_by_id(self, song_id: int) -> type[Song] | None:
        return self.db.query(Song).filter(Song.id == song_id).first()

    async def get_all(self):
        return (await self.db.execute(select(Song))).scalars().all()

    async def create_song(self, song_data: SongCreate) -> Song:
        db_song = Song(**song_data.model_dump())
        self.db.add(db_song)
        await self.db.commit()
        await self.db.refresh(db_song)
        return db_song

    def update(self, song_id: int, song: SongBase):
        return self.db.query(Song).filter(Song.id == song_id).update(song.dict())

    def delete(self, song_id: int):
        return self.db.query(Song).filter(Song.id == song_id).delete()

