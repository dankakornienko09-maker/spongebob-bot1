import asyncio
import logging
from aiogram import Bot, Dispatcher, types, F
from aiogram.filters import CommandStart
from aiogram.types import ReplyKeyboardMarkup, KeyboardButton

# ─── НАСТРОЙКИ ───────────────────────────────────────────────
TOKEN = "8758502675:AAFdoPoE7DvLh8hjJG-BcRX-jTDCVb1d5eY"

MANAGER        = "@managerspongebob"
MANAGER_LINK   = "https://t.me/managerspongebob"
ASSORTMENT_URL = "https://telegra.ph/Prajs-magazina-SpongeBob-05-22"
CHAT_URL       = "https://t.me/spongebobik_chat"
REVIEWS_URL    = "https://t.me/reviews_spongebobshop"
SHOP_NAME      = "SpongeBob Shop"
WORK_HOURS     = "ежедневно с 10:00 до 2:00 по МСК"

RULES_TEXT = """📋 Правила магазина "{name}"

1. Магазин несёт ответственность за качество продаваемого товара. Если качество вас не устроило — ждём вашего сообщения в службу поддержки (Support), решим эту проблему в самые кратчайшие сроки.

2. Магазин оставляет за собой право на отказ в обслуживании любого пользователя без объяснения причин. Деньги, в данном случае, возвращаются через службу поддержки на тот кошелёк, с которого производилась оплата.

3. Гарантия на товар 6 часов с момента покупки. Обращения, отправленные позже установленного правилами срока — не рассматриваются.

——————————————
Совершая покупки в нашем магазине вы автоматически соглашаетесь с данными правилами.""".format(name=SHOP_NAME)

# ─── КЛАВИАТУРА ──────────────────────────────────────────────
main_kb = ReplyKeyboardMarkup(
    keyboard=[
        [
            KeyboardButton(text="👤 Менеджер продаж"),
            KeyboardButton(text="📦 Ассортимент"),
        ],
        [
            KeyboardButton(text="💬 Чат для клиентов"),
            KeyboardButton(text="⭐ Отзывы"),
        ],
        [
            KeyboardButton(text="📋 Правила"),
        ],
    ],
    resize_keyboard=True,
)

# ─── БОТ И ДИСПЕТЧЕР ─────────────────────────────────────────
bot = Bot(token=TOKEN)
dp  = Dispatcher()

logging.basicConfig(level=logging.INFO)


# ─── ХЕНДЛЕРЫ ────────────────────────────────────────────────
@dp.message(CommandStart())
async def cmd_start(message: types.Message):
    await message.answer(
        f"🛒 Бот для заказа в нашем магазине\n\n"
        f"🕐 Работаем {WORK_HOURS}",
        reply_markup=main_kb,
    )


@dp.message(F.text == "👤 Менеджер продаж")
async def btn_manager(message: types.Message):
    await message.answer(
        f"👤 Свяжитесь с нашим менеджером:\n{MANAGER_LINK}",
        reply_markup=main_kb,
    )


@dp.message(F.text == "📦 Ассортимент")
async def btn_assortment(message: types.Message):
    await message.answer(
        f"📦 Посмотрите наш ассортимент:\n{ASSORTMENT_URL}",
        reply_markup=main_kb,
    )


@dp.message(F.text == "💬 Чат для клиентов")
async def btn_chat(message: types.Message):
    await message.answer(
        f"💬 Присоединяйтесь к нашему чату:\n{CHAT_URL}",
        reply_markup=main_kb,
    )


@dp.message(F.text == "⭐ Отзывы")
async def btn_reviews(message: types.Message):
    await message.answer(
        f"⭐ Почитайте отзывы наших клиентов:\n{REVIEWS_URL}",
        reply_markup=main_kb,
    )


@dp.message(F.text == "📋 Правила")
async def btn_rules(message: types.Message):
    await message.answer(RULES_TEXT, reply_markup=main_kb)


# ─── ЗАПУСК ──────────────────────────────────────────────────
async def main():
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
