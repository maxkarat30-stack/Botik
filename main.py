import asyncio
import logging
from aiogram import Bot, Dispatcher, types, F
from aiogram.filters import Command

# Твій токен вже тут
API_TOKEN = '8792510898:AAH0GcZ8dH4U9pZ2VugsKYeHAGyy84ZI9Yc'

logging.basicConfig(level=logging.INFO)

bot = Bot(token=API_TOKEN)
dp = Dispatcher()

@dp.message(Command("start"))
async def cmd_start(message: types.Message):
    kb = [
        [types.KeyboardButton(text="🎰 Зробити ставку"), types.KeyboardButton(text="📈 Мій баланс")]
    ]
    keyboard = types.ReplyKeyboardMarkup(keyboard=kb, resize_keyboard=True)
    await message.answer("Ласкаво просимо до казино! Натискай кнопку, щоб почати гру.", reply_markup=keyboard)

@dp.message(F.text == "🎰 Зробити ставку")
async def cmd_spin(message: types.Message):
    # Надсилаємо анімацію казино
    msg = await message.answer_dice(emoji="🎰")
    
    await asyncio.sleep(4) # Чекаємо на завершення анімації
    
    # Значення виграшу для "🎰": 1, 22, 43, 64 — це три однакових символи
    if msg.dice.value in [1, 22, 43, 64]:
        await message.answer("🎉 ПЕРЕМОГА! Ти зірвав куш!")
    else:
        await message.answer("😢 Не пощастило. Спробуй ще раз!")

@dp.message(F.text == "📈 Мій баланс")
async def cmd_balance(message: types.Message):
    await message.answer("Твій баланс: 1000 🪙 (демо-режим)")

async def main():
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
  
