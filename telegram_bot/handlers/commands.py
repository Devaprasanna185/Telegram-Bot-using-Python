"""
handlers/commands.py
All /command handlers for the bot.
"""

import os
import logging
import random
import requests
from datetime import datetime

from telegram import Update
from telegram.ext import ContextTypes

from utils.helpers import (
    get_random_quote, get_random_joke,
    main_reply_keyboard, main_inline_menu,
    weather_emoji, back_button,
)

logger = logging.getLogger(__name__)
WEATHER_API_KEY = os.getenv("WEATHER_API_KEY", "")


# ═══════════════════════════════════════════════════
#  /start
# ═══════════════════════════════════════════════════
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user = update.effective_user
    name = user.first_name or "there"

    text = (
        f"👋 *Hello, {name}!* Welcome to *UltimateBot* 🤖\n\n"
        f"I'm your smart Telegram assistant. Here's what I can do:\n\n"
        f"🌤 *Weather* — Live weather for any city\n"
        f"🎲 *Jokes* — Random jokes to make you laugh\n"
        f"💬 *Quotes* — Daily inspirational quotes\n"
        f"🧮 *Calculator* — Solve math expressions\n"
        f"⏰ *Reminders* — Set personal reminders\n"
        f"📊 *Polls* — Create instant polls\n"
        f"📸 *Media* — Handles photos & files\n\n"
        f"Use the buttons below or type /help for all commands!"
    )

    await update.message.reply_text(
        text,
        parse_mode="Markdown",
        reply_markup=main_reply_keyboard(),
    )
    await update.message.reply_text(
        "⚡ *Quick Menu:*",
        parse_mode="Markdown",
        reply_markup=main_inline_menu(),
    )

    logger.info(f"[/start] User: {user.full_name} | ID: {user.id}")


# ═══════════════════════════════════════════════════
#  /help
# ═══════════════════════════════════════════════════
async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = (
        "📋 *All Available Commands:*\n\n"
        "━━━━━━━━━━━━━━━━━━━━\n"
        "🔹 /start — Welcome & main menu\n"
        "🔹 /help — This help message\n"
        "🔹 /about — About this bot\n"
        "🔹 /id — Your Telegram info & ID\n"
        "🔹 /menu — Open interactive menu\n\n"
        "━━━━━━━━━━━━━━━━━━━━\n"
        "🌤 /weather `<city>` — Get live weather\n"
        "   _e.g. /weather Hyderabad_\n\n"
        "🎲 /joke — Random joke\n\n"
        "💬 /quote — Inspirational quote\n\n"
        "🧮 /calc `<math>` — Calculator\n"
        "   _e.g. /calc 15 * 8 + 20_\n\n"
        "📊 /poll `<question>` — Create a poll\n"
        "   _e.g. /poll Do you like Python?_\n\n"
        "⏰ /remind `<secs>` `<text>` — Reminder\n"
        "   _e.g. /remind 60 Drink water!_\n\n"
        "━━━━━━━━━━━━━━━━━━━━\n"
        "📸 Send a *photo* — I'll respond!\n"
        "📁 Send a *file* — I'll show file info\n"
        "🎭 Send a *sticker* — I'll react!\n"
    )
    await update.message.reply_text(text, parse_mode="Markdown")


# ═══════════════════════════════════════════════════
#  /about
# ═══════════════════════════════════════════════════
async def about_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = (
        "🤖 *About UltimateBot*\n\n"
        "📦 *Version:* 1.0.0\n"
        "🐍 *Language:* Python 3.10+\n"
        "📚 *Library:* python-telegram-bot v21\n"
        "🛠 *Features:* 11 commands + media handlers\n"
        f"🕐 *Server Time:* `{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}`\n\n"
        "Built from scratch with ❤️ using the Telegram Bot API.\n\n"
        "_Fork it, extend it, make it yours!_"
    )
    await update.message.reply_text(text, parse_mode="Markdown")


# ═══════════════════════════════════════════════════
#  /id
# ═══════════════════════════════════════════════════
async def id_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user = update.effective_user
    chat = update.effective_chat
    text = (
        "🪪 *Your Telegram Info:*\n\n"
        f"👤 *Name:* {user.full_name}\n"
        f"🆔 *User ID:* `{user.id}`\n"
        f"🐦 *Username:* @{user.username or 'not set'}\n"
        f"💬 *Chat ID:* `{chat.id}`\n"
        f"📋 *Chat Type:* `{chat.type}`\n"
        f"🌐 *Language:* `{user.language_code or 'unknown'}`"
    )
    await update.message.reply_text(text, parse_mode="Markdown")


# ═══════════════════════════════════════════════════
#  /menu
# ═══════════════════════════════════════════════════
async def menu_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "📱 *Choose an option:*",
        parse_mode="Markdown",
        reply_markup=main_inline_menu(),
    )


# ═══════════════════════════════════════════════════
#  /weather <city>
# ═══════════════════════════════════════════════════
async def weather_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not context.args:
        await update.message.reply_text(
            "🌍 Please tell me a city!\n"
            "Example: `/weather Hyderabad`",
            parse_mode="Markdown",
        )
        return
    city = " ".join(context.args)
    await _fetch_and_send_weather(update, city)


async def _fetch_and_send_weather(update: Update, city: str):
    """Fetch weather — live API if key available, else demo data."""
    if WEATHER_API_KEY:
        try:
            url = (
                f"https://api.openweathermap.org/data/2.5/weather"
                f"?q={city}&appid={WEATHER_API_KEY}&units=metric"
            )
            r = requests.get(url, timeout=8)
            data = r.json()

            if str(data.get("cod")) != "200":
                await update.message.reply_text(
                    f"❌ City *{city}* not found. Check spelling and try again!",
                    parse_mode="Markdown",
                )
                return

            name        = data["name"]
            country     = data["sys"]["country"]
            temp        = round(data["main"]["temp"])
            feels_like  = round(data["main"]["feels_like"])
            humidity    = data["main"]["humidity"]
            description = data["weather"][0]["description"].title()
            wind        = data["wind"]["speed"]
            visibility  = data.get("visibility", 0) // 1000
            emoji       = weather_emoji(description)

            text = (
                f"{emoji} *Weather in {name}, {country}*\n\n"
                f"🌡 *Temp:* {temp}°C  _(feels like {feels_like}°C)_\n"
                f"💧 *Humidity:* {humidity}%\n"
                f"💨 *Wind:* {wind} m/s\n"
                f"👁 *Visibility:* {visibility} km\n"
                f"📝 *Condition:* {description}"
            )
            await update.message.reply_text(text, parse_mode="Markdown")
            return
        except Exception as e:
            logger.warning(f"Weather API failed: {e}")

    # ── Demo mode (no API key) ────────────────────────────
    conditions = [
        ("☀️", "Clear Sky", random.randint(28, 40)),
        ("🌤️", "Partly Cloudy", random.randint(20, 30)),
        ("🌧️", "Light Rain", random.randint(15, 22)),
        ("⛈️", "Thunderstorm", random.randint(18, 25)),
        ("🌫️", "Foggy", random.randint(12, 18)),
    ]
    em, cond, temp = random.choice(conditions)
    text = (
        f"{em} *Weather in {city.title()}* _(Demo)_\n\n"
        f"🌡 *Temp:* {temp}°C\n"
        f"💧 *Humidity:* {random.randint(40, 85)}%\n"
        f"💨 *Wind:* {random.randint(5, 25)} km/h\n"
        f"📝 *Condition:* {cond}\n\n"
        f"_Add WEATHER\\_API\\_KEY in .env for live data_"
    )
    await update.message.reply_text(text, parse_mode="Markdown")


# ═══════════════════════════════════════════════════
#  /joke
# ═══════════════════════════════════════════════════
async def joke_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    # Try live API first
    try:
        r = requests.get(
            "https://official-joke-api.appspot.com/random_joke",
            timeout=5,
        )
        if r.status_code == 200:
            d = r.json()
            text = f"😂 *Joke Time!*\n\n*{d['setup']}*\n\n_{d['punchline']}_"
            await update.message.reply_text(text, parse_mode="Markdown")
            return
    except Exception:
        pass

    # Fallback to local jokes
    setup, punchline = get_random_joke()
    await update.message.reply_text(
        f"😂 *Joke Time!*\n\n*{setup}*\n\n_{punchline}_",
        parse_mode="Markdown",
    )


# ═══════════════════════════════════════════════════
#  /quote
# ═══════════════════════════════════════════════════
async def quote_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    quote, author = get_random_quote()
    await update.message.reply_text(
        f"💬 *Quote of the Moment:*\n\n_{quote}_\n\n— *{author}*",
        parse_mode="Markdown",
    )


# ═══════════════════════════════════════════════════
#  /calc <expression>
# ═══════════════════════════════════════════════════
async def calc_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not context.args:
        await update.message.reply_text(
            "🧮 Provide a math expression!\n"
            "Example: `/calc 25 * 4 + 10`\n\n"
            "Supports: `+  -  *  /  **  %  ()`",
            parse_mode="Markdown",
        )
        return

    expression = " ".join(context.args)

    # Whitelist: only safe math characters
    allowed = set("0123456789 +-*/.()%")
    clean = expression.replace("**", "")
    if not all(c in allowed for c in clean):
        await update.message.reply_text(
            "❌ Invalid characters! Only numbers and `+ - * / ** % ()` allowed.",
            parse_mode="Markdown",
        )
        return

    try:
        result = eval(expression, {"__builtins__": {}}, {})  # Safe eval
        result = round(float(result), 10)
        if result == int(result):
            result = int(result)
        await update.message.reply_text(
            f"🧮 *Calculator*\n\n"
            f"📥 `{expression}`\n"
            f"📤 = `{result}`",
            parse_mode="Markdown",
        )
    except ZeroDivisionError:
        await update.message.reply_text("❌ Can't divide by zero!")
    except Exception:
        await update.message.reply_text("❌ Invalid expression. Example: `/calc 12 * 3`", parse_mode="Markdown")


# ═══════════════════════════════════════════════════
#  /poll <question>
# ═══════════════════════════════════════════════════
async def poll_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not context.args:
        await update.message.reply_text(
            "📊 Provide a question!\n"
            "Example: `/poll Do you like Python?`",
            parse_mode="Markdown",
        )
        return

    question = " ".join(context.args)
    await update.message.reply_poll(
        question=question,
        options=["👍 Yes", "👎 No", "🤔 Maybe"],
        is_anonymous=False,
    )


# ═══════════════════════════════════════════════════
#  /remind <seconds> <message>
# ═══════════════════════════════════════════════════
async def remind_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if len(context.args) < 2:
        await update.message.reply_text(
            "⏰ Usage: `/remind <seconds> <your message>`\n"
            "Example: `/remind 30 Drink water!`",
            parse_mode="Markdown",
        )
        return

    try:
        delay = int(context.args[0])
        if delay <= 0 or delay > 3600:
            raise ValueError("Out of range")
    except ValueError:
        await update.message.reply_text("❌ Seconds must be a number between 1 and 3600.")
        return

    message = " ".join(context.args[1:])
    chat_id = update.effective_chat.id

    await update.message.reply_text(
        f"⏰ *Reminder set!*\n\n"
        f"I'll remind you in *{delay} seconds*:\n_{message}_",
        parse_mode="Markdown",
    )

    # Schedule the reminder using job queue
    context.job_queue.run_once(
        _send_reminder,
        when=delay,
        chat_id=chat_id,
        data=message,
        name=f"reminder_{chat_id}",
    )


async def _send_reminder(context: ContextTypes.DEFAULT_TYPE):
    """Callback fired when reminder timer expires."""
    await context.bot.send_message(
        chat_id=context.job.chat_id,
        text=f"⏰ *Reminder!*\n\n{context.job.data}",
        parse_mode="Markdown",
    )
