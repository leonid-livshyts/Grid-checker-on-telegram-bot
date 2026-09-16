from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes
from telegram_bot.config import get_settings
from telegram_bot.models import User
from telegram_bot.database import SessionLocal

_bot = None

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    async with SessionLocal() as db:
        new_user = User(chat_id=update.effective_chat.id)
        db.add(new_user)
        try:
            await db.commit()
        except Exception as e:
            await db.rollback()
            await update.message.reply_text("Something went wrong.")
            return
    await update.message.reply_text("Hello! Now you will get messages about your flat.")

async def start_telegram_bot():
    global _bot
    token = get_settings().token
    bot = ApplicationBuilder().token(token).build()
    bot.add_handler(CommandHandler("start", start))

    await bot.initialize()
    await bot.start()
    await bot.updater.start_polling(poll_interval=3)
    _bot = bot
    return bot

async def stop_telegram_bot(bot):
    await bot.updater.stop()
    await bot.stop()
    await bot.shutdown()

async def send_message(chat_id: int | str, text: str) -> None:
    await _bot.bot.send_message(chat_id=chat_id, text=text)
