from aiogram.client.default import DefaultBotProperties
from aiogram.enums import ParseMode
import asyncio
import logging
from aiogram import Bot, Dispatcher, F
from aiogram.filters import CommandStart
from aiogram.types import Message, CallbackQuery, InlineKeyboardMarkup, InlineKeyboardButton
import os
from dotenv import load_dotenv

load_dotenv()
BOT_TOKEN = os.getenv("BOT_TOKEN")


logging.basicConfig(level=logging.INFO, format="%(asctime)s - %(levelname)s - %(message)s")

bot = Bot(
    token=BOT_TOKEN,
    default=DefaultBotProperties(parse_mode=ParseMode.HTML)
)
dp = Dispatcher()


def main_menu() -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="📦 Our Services", callback_data="services")],
        [InlineKeyboardButton(text="💰 Prices", callback_data="prices")],
        [InlineKeyboardButton(text="📞 Contact", callback_data="contact")],
    ])


@dp.message(CommandStart())
async def cmd_start(message: Message):
    logging.info(f"User {message.from_user.id} started the bot")
    await message.answer(
        f"Hello, {message.from_user.first_name}! 👋\n\n"
        "I'm a demo menu bot. Choose an option below:",
        reply_markup=main_menu()
    )


@dp.callback_query(F.data == "services")
async def cb_services(call: CallbackQuery):
    logging.info(f"User {call.from_user.id} clicked: services")
    await call.message.edit_text(
        "📦 <b>Our Services</b>\n\n"
        "• Telegram bot development\n"
        "• Website creation\n"
        "• Business process automation",
        reply_markup=main_menu()
    )
    await call.answer()


@dp.callback_query(F.data == "prices")
async def cb_prices(call: CallbackQuery):
    logging.info(f"User {call.from_user.id} clicked: prices")
    await call.message.edit_text(
        "💰 <b>Prices</b>\n\n"
        "• Basic menu bot — $25\n"
        "• AI assistant bot — $60\n"
        "• Lead capture bot — $120",
        reply_markup=main_menu()
    )
    await call.answer()


@dp.callback_query(F.data == "contact")
async def cb_contact(call: CallbackQuery):
    logging.info(f"User {call.from_user.id} clicked: contact")
    await call.message.edit_text(
        "📞 <b>Contact</b>\n\n"
        "Email: demo@example.com\n"
        "Telegram: @demo_contact",
        reply_markup=main_menu()
    )
    await call.answer()


async def main():
    logging.info("Bot started")
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())