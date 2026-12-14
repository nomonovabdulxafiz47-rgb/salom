import asyncio
import logging
from aiogram import Bot, Dispatcher, types
from aiogram.filters.command import CommandStart

# BotFather'dan olingan tokenni shu yerga qo'ying
BOT_TOKEN = "SIZNING_BOT_TOKENINGIZ"

# Loglarni sozlash
logging.basicConfig(level=logging.INFO)

# Bot va Dispatcher obyektlarini yaratish
bot = Bot(token=BOT_TOKEN)
dp = Dispatcher()

# /start buyrug'iga javob
@dp.message(CommandStart())
async def cmd_start(message: types.Message):
    user_name = message.from_user.first_name
    await message.answer(f"Assalomu alaykum, {user_name}! Salom botga xush kelibsiz!")

# Boshqa barcha matnli xabarlarga javob
@dp.message()
async def echo_salom(message: types.Message):
    if message.text and "salom" in message.text.lower():
        await message.answer("Vaalaykum assalom! Qandaysiz?")
    else:
        await message.answer("Salom! Menga 'Salom' deb yozing.")

# Botni ishga tushirish
async def main():
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
