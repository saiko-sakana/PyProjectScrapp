from contextlib import asynccontextmanager
from fastapi import FastAPI
from src.database.db import engine, Base
from src.routers.songs_router import  router as song_router


# 1. Объявляем функцию жизненного цикла
@asynccontextmanager
async def lifespan(app: FastAPI):
    # ВАЖНО: Следующие строки имеют отступ (4 пробела),
    # потому что они находятся ВНУТРИ функции lifespan
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)

    print("Database created")
    yield
    # Конец функции lifespan

app = FastAPI(title="Spotify Scrapper API", lifespan=lifespan)

app.include_router(song_router, prefix="/api", tags=["Songs"])
