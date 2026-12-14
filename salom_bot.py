import os
import asyncio
import logging
from aiogram import Bot, Dispatcher, types
from aiogram.filters.command import CommandStart

BOT_TOKEN = os.getenv("BOT_TOKEN")

if not BOT_TOKEN:
    raise ValueError("BOT_TOKEN muhit o'zgaruvchisi (Environment Variable) topilmadi!")

logging.basicConfig(level=logging.INFO)

bot = Bot(token=BOT_TOKEN)
dp = Dispatcher()

@dp.message(CommandStart())
async def cmd_start(message: types.Message):
    user_name = message.from_user.first_name
    await message.answer(f"Assalomu alaykum, {user_name}! Salom botga xush kelibsiz!")

@dp.message()
async def echo_salom(message: types.Message):
    if message.text and "salom" in message.text.lower():
        await message.answer("Vaalaykum assalom! Qandaysiz?")
    else:
        await message.answer("Salom! Menga 'Salom' deb yozing.")

async def main():
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
