from contextlib import asynccontextmanager
from fastapi import FastAPI
from telegram_bot.database import engine
from telegram_bot.models import Base
from telegram_bot.telegram_bot import start_telegram_bot, stop_telegram_bot
from telegram_bot.device import device_router
from uvicorn import run
from telegram_bot.config import get_settings

settings = get_settings()

settings.db_folder.mkdir(exist_ok=True)

async def init_models():
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)

@asynccontextmanager
async def lifespan(app):
    bot = await start_telegram_bot()
    await init_models()
    yield
    await stop_telegram_bot(bot)
app = FastAPI(lifespan=lifespan, debug=True)

app.include_router(device_router)

@app.get("/ping")
def ping():
    return "pong"


if __name__ == '__main__':
    run(app, host='0.0.0.0', port=5000)
