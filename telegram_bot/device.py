from fastapi import APIRouter, status
from pydantic import BaseModel
from telegram_bot.telegram_bot import send_message
from telegram_bot.models import User
from sqlalchemy.future import select
from telegram_bot.db_tools import db_dependency

device_router = APIRouter(
    prefix='/device',
    tags=['device'],
)

class ChangeObj(BaseModel):
    home: bool
    invertor: bool
    grid: bool


@device_router.post('/', status_code=status.HTTP_200_OK)
async def change(data: ChangeObj, db: db_dependency):
    query = select(User)
    result = await db.execute(query)
    users = result.scalars().all()

    message = (f"Місцеве світло {'Є' if data.model_dump()['grid'] else 'Нема'}, \n"
               f"Інвертор {'Працює' if data.model_dump()['invertor'] else 'Не працює'}, \n"
               f"Світло у домі {'Є' if data.model_dump()['home'] else 'Нема'}")
    for user in users:
        await send_message(chat_id=user.chat_id, text=str(message))

    return status.HTTP_200_OK

