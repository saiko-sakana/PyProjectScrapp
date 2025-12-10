from sqlalchemy.orm import Session
from sqlalchemy.sql import select
from src.models.song import Song
from src.schemas.song_schema import SongBase, SongCreate, SongUpdate


class SongRepository:
    def __init__(self, db:Session):
        self.db = db

    async def get_song_by_id(self, song_id: int) -> Song | None:
        return await self.db.get(Song, song_id)

    async def get_all(self):
        return (await self.db.execute(select(Song))).scalars().all()

    async def create_song(self, song_data: SongCreate) -> Song:
        db_song = Song(**song_data.model_dump())
        self.db.add(db_song)
        await self.db.commit()
        await self.db.refresh(db_song)
        return db_song

    async def update_song(self, song_id: int, song_update: SongUpdate) -> Song | None:
        db_song = await self.get_song_by_id(song_id)
        if not db_song:
            return None

        update_data = song_update.model_dump(exclude_unset=True)

        for key, value in update_data.items():
            setattr(db_song, key, value)

        await self.db.commit()
        await self.db.refresh(db_song)
        return db_song


    def delete(self, song_id: int):
        return self.db.query(Song).filter(Song.id == song_id).delete()

