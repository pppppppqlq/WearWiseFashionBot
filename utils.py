import os
import aiohttp


# -----------------------------------------------------
# Создание нужных папок
# -----------------------------------------------------
def ensure_folders():
    os.makedirs("wardrobe", exist_ok=True)
    os.makedirs("models", exist_ok=True)


# -----------------------------------------------------
# Получение погоды по координатам
# -----------------------------------------------------
async def get_weather(lat, lon, api_key):
    url = (
        f"https://api.openweathermap.org/data/2.5/weather?"
        f"lat={lat}&lon={lon}&appid={api_key}&units=metric&lang=ru"
    )

    try:
        async with aiohttp.ClientSession() as session:
            async with session.get(url) as resp:
                if resp.status != 200:
                    return None
                data = await resp.json()

        return {
            "temp": data["main"]["temp"],
            "feels_like": data["main"]["feels_like"],
            "condition": data["weather"][0]["description"]
        }

    except:
        return None


# -----------------------------------------------------
# Рекомендации одежды по погоде
# -----------------------------------------------------
def recommend_outfit(weather):
    temp = weather["temp"]
    condition = weather["condition"]

    outfit = []

    # Верх по температуре
    if temp > 20:
        outfit.append("Футболка или лёгкая рубашка")
    elif 10 < temp <= 20:
        outfit.append("Худи или лёгкая куртка")
    elif 0 < temp <= 10:
        outfit.append("Тёплая куртка")
    else:
        outfit.append("Зимняя куртка или пуховик")

    # Добавить обувь
    if "дожд" in condition:
        outfit.append("Водонепроницаемая обувь")
    else:
        outfit.append("Кеды или удобная повседневная обувь")

    return " + ".join(outfit)
