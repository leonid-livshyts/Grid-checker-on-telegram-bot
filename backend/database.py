from sqlalchemy.ext.asyncio import create_async_engine, async_sessionmaker
from telegram_bot.config import get_settings

settings = get_settings()
DB_URL = f"sqlite+aiosqlite:///{settings.db_folder}/app.db"
engine = create_async_engine(DB_URL)
SessionLocal = async_sessionmaker(bind=engine)
