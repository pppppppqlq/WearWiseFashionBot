import os
import asyncio
from aiogram import Bot, Dispatcher, F
from aiogram.types import Message, ContentType
from aiogram.filters import Command
from dotenv import load_dotenv

from classifier import classify_image
from utils import get_weather, recommend_outfit, ensure_folders

load_dotenv()

BOT_TOKEN = os.getenv("BOT_TOKEN")
WEATHER_API_KEY = os.getenv("WEATHER_API_KEY")

bot = Bot(BOT_TOKEN)
dp = Dispatcher()

# Создаём рабочие папки wardrobe/models
ensure_folders()


# -----------------------------------------------------
# /start
# -----------------------------------------------------
@dp.message(Command("start"))
async def start_cmd(msg: Message):
    await msg.answer(
        "Привет! 👋 Я помогу подобрать одежду по погоде, стилю и событию.\n"
        "Отправь свою геолокацию, чтобы я узнал погоду 🌦"
    )


# -----------------------------------------------------
# Приём геолокации
# -----------------------------------------------------
@dp.message(F.location)
async def get_location(msg: Message):
    lat = msg.location.latitude
    lon = msg.location.longitude

    weather_data = await get_weather(lat, lon, WEATHER_API_KEY)

    if not weather_data:
        await msg.answer("Не удалось получить погоду 😞 Попробуй позже.")
        return

    outfit = recommend_outfit(weather_data)

    await msg.answer(
        f"🌡 Температура: {weather_data['temp']}°C\n"
        f"🌬 Ощущается как: {weather_data['feels_like']}°C\n\n"
        f"Рекомендация по одежде:\n{outfit}"
    )

    await msg.answer("Хочешь загрузить фото из гардероба? 📸")


# -----------------------------------------------------
# Классификация фото одежды
# -----------------------------------------------------
@dp.message(F.photo)
async def receive_clothes_photo(msg: Message):
    largest_photo = msg.photo[-1]
    file = await bot.get_file(largest_photo.file_id)

    file_path = file.file_path
    saved_path = f"wardrobe/{largest_photo.file_id}.jpg"

    await bot.download_file(file_path, saved_path)

    predicted_class = classify_image(saved_path)

    await msg.answer(f"Фото сохранено!\nОпределено как: {predicted_class} 👗")


# -----------------------------------------------------
# Fallback
# -----------------------------------------------------
@dp.message()
async def fallback(msg: Message):
    await msg.answer("Отправь геолокацию или фото одежды 👗")


# -----------------------------------------------------
# MAIN
# -----------------------------------------------------
async def main():
    print("Bot started...")
    await dp.start_polling(bot)

if name == "__main__":
    asyncio.run(main())
