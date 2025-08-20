from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession
from sqlalchemy.orm import sessionmaker
import os

from app.config import settings

DATABASE_URL = f"postgresql+asyncpg://{settings.POSTGRES_USER}:" \
               f"{settings.POSTGRES_PASSWORD}@" \
               f"{settings.POSTGRES_HOST}:" \
               f"{settings.POSTGRES_PORT}/" \
               f"{settings.POSTGRES_DB}"

engine = create_async_engine(DATABASE_URL, echo=True)
async_session = sessionmaker(engine, class_=AsyncSession, expire_on_commit=False)