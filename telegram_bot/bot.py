#!/usr/bin/env python3
"""
===============================================================
  ULTIMATE TELEGRAM BOT — Built from Scratch with Python
===============================================================
  Features:
    ✅ /start  — Welcome + Reply Keyboard
    ✅ /help   — All commands list
    ✅ /weather <city> — Live weather info
    ✅ /joke   — Random jokes (live API + fallback)
    ✅ /quote  — Inspirational quotes
    ✅ /calc <expr> — Safe math calculator
    ✅ /poll   — Create a quick poll
    ✅ /remind <seconds> <text> — Set a reminder
    ✅ /id     — Show your Telegram info
    ✅ /menu   — Inline button menu
    ✅ Photo / Sticker / Document handlers
    ✅ Inline keyboard callbacks
    ✅ Error handling + logging
===============================================================
  HOW TO RUN:
    1. pip install -r requirements.txt
    2. Copy .env.example to .env and add your BOT_TOKEN
    3. python bot.py
===============================================================
"""

import logging
import os
from dotenv import load_dotenv
from telegram.ext import (
    ApplicationBuilder,
    CommandHandler,
    MessageHandler,
    CallbackQueryHandler,
    filters,
)

from handlers.commands import (
    start, help_command, about_command, id_command,
    menu_command, weather_command, joke_command,
    quote_command, calc_command, poll_command,
    remind_command,
)
from handlers.messages import (
    handle_text, handle_photo, handle_sticker, handle_document
)
from handlers.callbacks import callback_handler
from telegram import Update

# ── Load .env ──────────────────────────────────────────────
load_dotenv()
BOT_TOKEN = os.getenv("BOT_TOKEN", "")

# ── Logging ────────────────────────────────────────────────
logging.basicConfig(
    format="%(asctime)s | %(levelname)-8s | %(name)s | %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S",
    level=logging.INFO,
)
logger = logging.getLogger(__name__)


# ── Error Handler ──────────────────────────────────────────
async def error_handler(update: object, context):
    logger.error(f"Exception while handling update: {context.error}", exc_info=True)
    if isinstance(update, Update) and update.effective_message:
        await update.effective_message.reply_text(
            "⚠️ Oops! Something went wrong. Please try again or use /start."
        )


# ── Main ───────────────────────────────────────────────────
def main():
    print("\n" + "═" * 55)
    print("   🤖  ULTIMATE TELEGRAM BOT  — Starting...")
    print("═" * 55)

    if not BOT_TOKEN:
        print("\n❌  ERROR: BOT_TOKEN not found!")
        print("   → Create a .env file with: BOT_TOKEN=your_token")
        print("   → Get a token from @BotFather on Telegram\n")
        return

    app = ApplicationBuilder().token(BOT_TOKEN).build()

    # ── Commands
    app.add_handler(CommandHandler("start",   start))
    app.add_handler(CommandHandler("help",    help_command))
    app.add_handler(CommandHandler("about",   about_command))
    app.add_handler(CommandHandler("id",      id_command))
    app.add_handler(CommandHandler("menu",    menu_command))
    app.add_handler(CommandHandler("weather", weather_command))
    app.add_handler(CommandHandler("joke",    joke_command))
    app.add_handler(CommandHandler("quote",   quote_command))
    app.add_handler(CommandHandler("calc",    calc_command))
    app.add_handler(CommandHandler("poll",    poll_command))
    app.add_handler(CommandHandler("remind",  remind_command))

    # ── Message Handlers
    app.add_handler(MessageHandler(filters.PHOTO,           handle_photo))
    app.add_handler(MessageHandler(filters.Sticker.ALL,     handle_sticker))
    app.add_handler(MessageHandler(filters.Document.ALL,    handle_document))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_text))

    # ── Inline Keyboard Callbacks
    app.add_handler(CallbackQueryHandler(callback_handler))

    # ── Error Handler
    app.add_error_handler(error_handler)

    print("✅  Handlers registered")
    print("🚀  Bot is LIVE! Press Ctrl+C to stop.\n")
    logger.info("Bot started successfully.")

    app.run_polling(allowed_updates=Update.ALL_TYPES)


if __name__ == "__main__":
    import asyncio
    import sys

    if sys.platform == "win32":
        asyncio.set_event_loop_policy(asyncio.WindowsSelectorEventLoopPolicy())

    loop = asyncio.new_event_loop()
    asyncio.set_event_loop(loop)
    main()
