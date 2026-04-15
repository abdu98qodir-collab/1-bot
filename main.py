# pip install -U aiogram

import asyncio
import logging
import sys
from os import getenv

from aiogram import Bot, Dispatcher, html
from aiogram.client.default import DefaultBotProperties
from aiogram.enums import ParseMode
from aiogram.filters import CommandStart, Command
from aiogram.types import Message
from aiogram.types import FSInputFile


TOKEN = "8706132020:AAHsUQN3VSCCW7C7b4fKhQ7o5kWL-XLX28M"

dp = Dispatcher()

@dp.message(CommandStart())
async def command_start_handler(message: Message) -> None:
    await message.answer(f"Hello, {html.bold(message.from_user.full_name)}!")

@dp.message(Command("1-mehmonxona"))
async def yordam_info(message: Message):
    a = FSInputFile("imegs/a.png")
    await message.answer_photo(photo=a, caption=
            "🏨 Hilton Hotel\n"
            "📍 Toshkent\n"
            "💰 Narxi: 500 000 so'm\n"
            "📞 Tel: +998 90 111 11 11")

@dp.message(Command("2-mehmonxona"))
async def yordam_info(message: Message):
    a = FSInputFile("imegs/a1.png")
    await message.answer_photo(photo=a, caption=
            "🏨 Grand Plaza\n"
            "📍 Samarqand\n"
            "💰 Narxi: 420 000 so'm\n"
            "📞 Tel: +998 90 222 22 22")

@dp.message(Command("3-mehmonxona"))
async def yordam_info(message: Message):
    a = FSInputFile("imegs/a2.png")
    await message.answer_photo(photo=a, caption=
            "🏨 City Hotel\n"
            "📍 Buxoro\n"
            "💰 Narxi: 380 000 so'm\n"
            "📞 Tel: +998 90 333 33 33")

@dp.message(Command("4-mehmonxona"))
async def yordam_info(message: Message):
    a = FSInputFile("imegs/a3.png")
    await message.answer_photo(photo=a, caption=
            "🏨 Palace Inn\n"
            "📍 Xiva\n"
            "💰 Narxi: 450 000 so'm\n"
            "📞 Tel: +998 90 444 44 44")


@dp.message(Command("5-mehmonxona"))
async def yordam_info(message: Message):
    a = FSInputFile("imegs/a4.png")
    await message.answer_photo(photo=a, caption=
            "🏨 Asia Hotel\n"
            "📍 Andijon\n"
            "💰 Narxi: 350 000 so'm\n"
            "📞 Tel: +998 90 555 55 55")





@dp.message()
async def echo_handler(message: Message) -> None:
    try:
        await message.send_copy(chat_id=message.chat.id)
    except TypeError:
        await message.answer("Nice try!")

async def main() -> None:
    bot = Bot(token=TOKEN, default=DefaultBotProperties(parse_mode=ParseMode.HTML))
    await dp.start_polling(bot)

if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO, stream=sys.stdout)
    asyncio.run(main())