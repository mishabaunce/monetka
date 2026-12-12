
import asyncio
import os

from aiogram import Bot, Dispatcher
from aiogram.filters import CommandStart
from aiogram.types import Message
from dotenv import load_dotenv

load_dotenv()

TOKEN = os.getenv("BOT_TOKEN")

dp = Dispatcher()


@dp.message(CommandStart())
async def start(message: Message):
    await message.answer(
        "Привет! Это MONETKA.\n\n"
        "Твоя виртуальная экономика начинается здесь.\n"
        "Скоро ты сможешь зарабатывать монеты, "
        "покупать улучшения и развивать свою империю.\n\n"
        "Следи за обновлениями!"
    )


async def main():
    if not TOKEN:
        raise ValueError("Не найден BOT_TOKEN в переменных окружения")

    bot = Bot(token=TOKEN)
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())
