from sqlalchemy import String
from sqlalchemy.orm import Mapped, mapped_column
from src.database.db import Base


class Song(Base):
    __tablename__ = 'songs'
    id: Mapped[int] = mapped_column(primary_key=True)
    title:Mapped[str] = mapped_column(String(30))
    artist:Mapped[str] = mapped_column(String(30))