"""
handlers/callbacks.py
Handles all InlineKeyboardButton callback queries.
"""

import random
import logging
import requests
from datetime import datetime

from telegram import Update, InlineKeyboardMarkup, InlineKeyboardButton
from telegram.ext import ContextTypes

from utils.helpers import (
    get_random_quote, get_random_joke,
    main_inline_menu, back_button,
)

logger = logging.getLogger(__name__)


async def callback_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()  # Acknowledge button tap (removes loading indicator)
    data = query.data

    logger.info(f"[CALLBACK] {query.from_user.full_name} pressed: {data}")

    # ── Joke ──────────────────────────────────────────────
    if data == "m_joke":
        try:
            r = requests.get("https://official-joke-api.appspot.com/random_joke", timeout=5)
            if r.status_code == 200:
                d = r.json()
                text = f"😂 *Joke Time!*\n\n*{d['setup']}*\n\n_{d['punchline']}_"
            else:
                raise Exception()
        except Exception:
            setup, punchline = get_random_joke()
            text = f"😂 *Joke Time!*\n\n*{setup}*\n\n_{punchline}_"

        await query.edit_message_text(
            text,
            parse_mode="Markdown",
            reply_markup=InlineKeyboardMarkup([
                [InlineKeyboardButton("🎲 Another", callback_data="m_joke"),
                 InlineKeyboardButton("⬅️ Back", callback_data="m_back")],
            ]),
        )

    # ── Quote ─────────────────────────────────────────────
    elif data == "m_quote":
        quote, author = get_random_quote()
        await query.edit_message_text(
            f"💬 *Quote:*\n\n_{quote}_\n\n— *{author}*",
            parse_mode="Markdown",
            reply_markup=InlineKeyboardMarkup([
                [InlineKeyboardButton("🔄 New Quote", callback_data="m_quote"),
                 InlineKeyboardButton("⬅️ Back", callback_data="m_back")],
            ]),
        )

    # ── Weather prompt ────────────────────────────────────
    elif data == "m_weather":
        await query.edit_message_text(
            "🌍 *Weather Lookup*\n\nType in the chat:\n`/weather <city>`\n\nExample: `/weather London`",
            parse_mode="Markdown",
            reply_markup=back_button(),
        )

    # ── Calculator prompt ─────────────────────────────────
    elif data == "m_calc":
        await query.edit_message_text(
            "🧮 *Calculator*\n\nType in the chat:\n`/calc <expression>`\n\nExample: `/calc 25 * 4 + 10`",
            parse_mode="Markdown",
            reply_markup=back_button(),
        )

    # ── Bot Info ──────────────────────────────────────────
    elif data == "m_info":
        await query.edit_message_text(
            f"📊 *Bot Info*\n\n"
            f"🤖 Name: UltimateBot\n"
            f"🐍 Built with: Python + PTB\n"
            f"📦 Version: 1.0.0\n"
            f"🕐 Time: `{datetime.now().strftime('%d/%m/%Y %H:%M:%S')}`\n\n"
            f"_Type /help for all commands_",
            parse_mode="Markdown",
            reply_markup=back_button(),
        )

    # ── Back to menu ──────────────────────────────────────
    elif data == "m_back":
        await query.edit_message_text(
            "📱 *Choose an option:*",
            parse_mode="Markdown",
            reply_markup=main_inline_menu(),
        )

    # ── Close ─────────────────────────────────────────────
    elif data == "m_close":
        await query.edit_message_text("✅ Menu closed. Type /menu to reopen.")
