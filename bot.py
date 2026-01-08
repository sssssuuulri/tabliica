import re
import requests
from datetime import datetime
from telegram import Update
from telegram.ext import ApplicationBuilder, MessageHandler, filters, ContextTypes


# 👉 ВСТАВЬ СЮДА СВОЙ APPS SCRIPT URL
APPS_URL = "https://script.google.com/macros/s/AKfycbyaYN9E-Qlr9MxLpM_IS5EjZ69QUYUdnJwwt35Hi8tDOIL5XbHvwx09JrRQ1umvdYLR/exec"


# 👉 TOKEN бота от @BotFather
TOKEN = "8045924299:AAH_vsaZ80U92xslFmDls9lmPs9RUcJlShI"


def parse_message(text: str) -> dict:
    # убираем эмодзи
    clean = re.sub(r"[^\w\s@:,.+/-]", "", text, flags=re.UNICODE)

    patterns = {
        "first_name": r"Имя\s*:\s*(.+)",
        "last_name": r"Фамилия\s*:\s*(.+)",
        "city": r"Город\s*:\s*(.+)",
        "phone": r"Телефон\s*:\s*(.+)",
        "email": r"Email\s*:\s*(.+)",
        "mentor": r"Наставник\s*:\s*(.+)",
        "tab": r"Вышестоящий\s+ТАБ\s+тим\s*:\s*(.+)",
        "time": r"Время\s+оформления\s*:\s*(.+)",
        "order": r"Номер\s+заказа\s*:\s*(.+)",
    }

    result = {}
    for key, pat in patterns.items():
        m = re.search(pat, clean, re.IGNORECASE)
        if m:
            result[key] = m.group(1).strip()

    return result


async def handle(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not update.message or not update.message.text:
        return

    data = parse_message(update.message.text)

    if not data:
        return

    # номер строки — по факту можем оставить пустым (таблица сама считает)
    data["number"] = ""

    requests.post(APPS_URL, json=data)


async def main():
    app = ApplicationBuilder().token(TOKEN).build()
    app.add_handler(MessageHandler(filters.ALL, handle))
    await app.run_polling()


if name == "__main__":
    import asyncio
    asyncio.run(main())
