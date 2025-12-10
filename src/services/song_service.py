from sqlalchemy.orm import Session

from src.repository.song_repo import SongRepository
from src.schemas.song_schema import SongCreate, SongUpdate


class SongService:
    def __init__(self, db: Session):
        self.repo = SongRepository(db)

    def get_song_by_id(self, song_id: int):
        return self.repo.get_song_by_id(song_id)

    async def get_all(self):
        return await self.repo.get_all()

    async def create_song(self, song: SongCreate):
        return await self.repo.create_song(song)

    async def update_song(self, song_id: int, song: SongUpdate):
        return await self.repo.update_song(song_id, song)

    def delete_song(self, song_id: int):
        return self.repo.delete_song(song_id)



